# Glaser et al. 2020, Machine Learning for Neural Decoding

eNeuro 7(4). https://www.eneuro.org/content/7/4/ENEURO.0506-19.2020
Read in full on 19 Oct 2026.

## What it does (my words)

- Provides a toolkit and resources for applying machine learning to build neural decoders.
- Neural decoding uses activity recorded from the brain to make predictions about variables in the outside world.
- Compares classical decoders (Wiener filter, Wiener cascade, Kalman filter, naive Bayes) with modern ones (SVR, XGBoost, simple RNN, GRU, LSTM) on motor cortex, somatosensory cortex and hippocampus data.
- Finds that modern methods, LSTMs in particular, outperform the classical ones, but by the no free lunch theorem no single algorithm wins everywhere, so you experiment per application.
- Recurrent decoding carries state forward; non-recurrent decoding maps one window to one output. Cross-validation and the same discipline for hyperparameter selection make the comparison fair.

## Answers

**Why bins before the current one for motor cortex, and bins after for the sensory datasets?**

**What R² does ridge (their Wiener filter) get on motor cortex?** This is my target.

## What is different about my setup

- Their R² is on sorted units; mine is on pooled threshold crossings, so expect lower. Why:
- Their bins are 50 ms with bins before and after; I am using 50 ms and will try 20 ms later for the on-device cadence.

## Open doubts

-
