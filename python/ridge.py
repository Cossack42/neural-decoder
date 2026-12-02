from pathlib import Path

import numpy as np

DATA_PATH = Path(__file__).parent.parent / "data" / "indy_20160407_02_binned.npz"


# Function to allow data to be loaded into the model
def load_binned(path: Path) -> tuple[np.ndarray, np.ndarray]:
    """Return X (T, n_channels) spike counts and Y (T, 2) velocity in mm/s."""
    data = np.load(path)
    return data["X"], data["Y"]


def make_lagged(x, n_lags):
    num_observations = x.shape[0]
    num_neurons = x.shape[1]
    surrounding_bins = n_lags
    x_lagged = np.empty([num_observations - surrounding_bins + 1, surrounding_bins, num_neurons])

    start_idx = 0
    for i in range(num_observations - surrounding_bins + 1):
        end_idx = start_idx + surrounding_bins
        x_lagged[i, :, :] = x[start_idx:end_idx, :]
        start_idx += 1
    return x_lagged.reshape(x_lagged.shape[0], -1)

def align_targets(y, n_lags):
    y_aligned = y[n_lags - 1:, :]
    return y_aligned

def split_chronological(x, y, train_frac=0.8, val_frac=0.2):
    n = x.shape[0]
    test_start = int(n * train_frac)
    val_start = int(test_start * (1 - val_frac))
    x_train = x[:val_start, :]
    y_train = y[:val_start, :]
    x_val = x[val_start:test_start, :]
    y_val = y[val_start:test_start, :]
    x_test = x[test_start:, :]
    y_test = y[test_start:, :]
    return (x_train, y_train), (x_val, y_val), (x_test, y_test)

def fit_standardise(x_train):
    mean = x_train.mean(axis=0)
    std = x_train.std(axis=0, ddof=1)
    std[std==0] = 1.0

    return (mean, std)

def apply_standardiser(x, mean, std):
    return (x - mean) / std

def ridge_fit(x_train, y_train, lam):
    x_mean = np.mean(x_train, axis=0)
    y_mean = np.mean(y_train, axis=0)
    x_centre = x_train - x_mean
    y_centre = y_train - y_mean
    x_centre_transposed = np.transpose(x_centre)
    A = x_centre_transposed @ x_centre + lam * np.eye(x_train.shape[1])
    B = x_centre_transposed @ y_centre
    W = np.linalg.solve(A, B)
    b = y_mean - x_mean @ W
    return (W, b)

def ridge_predict(X, W, b):
    return np.dot(X, W) + b

def r2_score(y_true, y_pred):
    R2_list = []
    for i in range(y_true.shape[1]):
        y_mean = np.mean(y_true[:, i])
        R2 = 1 - np.sum((y_true[:, i] - y_pred[:, i])**2) / np.sum((y_true[:, i] - y_mean)**2)
        R2_list.append(R2)
    R2_array = np.array(R2_list)
    return R2_array

def main():
    X, Y = load_binned(DATA_PATH)
    X = make_lagged(X, 10)
    Y =  align_targets(Y, 10)
    train, val, test = split_chronological(X, Y)
    train_mean, train_std = fit_standardise(train[0])
    x_standardised_train = apply_standardiser(train[0], train_mean, train_std)
    val_mean, val_std = fit_standardise(train[0])
    x_standardised_val = apply_standardiser(val[0], val_mean, val_std)
    test_lams = [0.1, 1, 10, 100, 1000, 5000, 10000]
    accuracy = float("-inf")
    best_lam = 0
    for lam in test_lams:
        W, b = ridge_fit(x_standardised_train, train[1], lam)
        prediction = ridge_predict(x_standardised_val, W, b)
        r2 = r2_score(val[1], prediction)
        if np.mean(r2) > accuracy:
            accuracy = np.mean(r2)
            best_lam = lam
    x_trval = np.concatenate([train[0], val[0]], axis=0)
    y_trval = np.concatenate([train[1], val[1]], axis=0)
    trval_mean, trval_std = fit_standardise(x_trval)
    x_standardised_trval = apply_standardiser(x_trval, trval_mean, trval_std)
    W, b = ridge_fit(x_standardised_trval, y_trval, best_lam)
    x_standardised_test = apply_standardiser(test[0], trval_mean, trval_std)
    prediction = ridge_predict(x_standardised_test, W, b)
    r2 = r2_score(test[1], prediction)
    accuracy = np.mean(r2)
    print("Best R2: ", r2)
    print("Best lam: ", best_lam)

if __name__ == "__main__":
    main()



