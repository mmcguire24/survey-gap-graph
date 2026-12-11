---
paper_id: jfec-nbag019
doi: 10.1093/jjfinec/nbag019
title: Neural-Network Volatility Forecasting
authors: ["Chen Liu", "Minh-Ngoc Tran", "Chao Wang", "Richard Gerlach", "Robert Kohn"]
journal: Journal of Financial Econometrics
date: 2026-07-07
source_url: https://arxiv.org/pdf/2309.02072
source_version: arXiv preprint v6 (submitted version, 20 Feb 2025); published version may differ
read_method: full text extracted by script (kg/fetch_fulltext.py), read in full by paper-reader subagent
gaps_in_reading: ["figures 1-7 not visible in text (scaling curves, news impact curve, ES forecast plots)", "appendices A.1-A.6 (summary statistics, GARCH parameter Table A.3, residual analysis, training configuration) not in the text file", "several citations are empty in the extracted text"]
read_date: 2026-12-11
record_version: 1
---

## Research question
Does training one neural volatility model on a large pool of stock return series (global training) beat per-stock (local) training of neural nets and of GARCH-type models, and how do pool size and diversity matter?

## Setup and estimand
Daily demeaned returns y_t = sigma_t eps_t with Gaussian errors; sigma_t is a function of past returns only. Local training fits parameters per series; global training fits one parameter set by minimising the pooled Gaussian negative log-likelihood over N series. Targets are one-day-ahead volatility, VaR and ES forecasts, judged out of sample by NLL, quantile loss, an asymmetric-Laplace joint VaR/ES loss and the Model Confidence Set.

## Data
Daily closing prices of more than 12000 stocks from 10 exchanges, Reuters Refinitiv Workspace, 1 January 2014 to 1 January 2024; 11,771 stocks kept after requiring at least 1,260 training observations. Split 60/20/20: training 2014-2019, validation 2020-2021, test 2022-2023; 10,240 series for training and supervised evaluation, 1,531 held out as unseen (zero-shot), plus 10,000 random artificial portfolios. Access: proprietary vendor data; a pre-trained model is on GitHub.

## Methods
- Basic RNN, LSTM and GRU volatility networks with ReLU output, about 500 parameters each (21, 12 and 10 hidden units)
- GARCH(1,1), GJR and EGARCH baselines, local and global
- Data scaling: training set size doubled from 10 to 10,240 series, other settings fixed
- Group-specific versus size-matched random diverse training sets by country and industry
- Temporal importance by shortening the input window and measuring NLL change
- News impact curve by simulation, outlier injection experiment, 10,000 random portfolios

## Assumptions (as stated or clearly required)
- Series share common volatility patterns but are modelled as independent; the likelihood treats stocks as independent
- Gaussian conditional errors in the training loss
- Test-period behaviour resembles training-period behaviour well enough for a fixed network (no retraining)
- Stocks with at least five years of training data represent the stocks of interest, including newly listed ones
- Stylised volatility facts are learned from pooled data rather than imposed

## Evaluation design
Out-of-sample one-day-ahead forecasts for 2022-2023. Supervised evaluation uses only the 10 series of the smallest training set; zero-shot uses the 1,531 unseen series. Local econometric baselines are re-estimated daily on an expanding window from 2014; the universal LSTM uses a rolling 252-day window and no retraining. Model Confidence Set at the 5% level per stock or portfolio. A single run per training-set size is reported; no repetition over random draws or seeds is shown.

## Key results (with numbers)
- Local models (Table 1, average NLL): GARCH 2.261, RNN 2.273, GRU 2.269, LSTM 2.266; win rates against GARCH 17%, 29% and 32%. The text says the best NN beats GARCH in only 34% of stocks.
- Global GARCH is worse than local GARCH even when trained on 10 series and parameters stabilise beyond 160 series; global NNs overtake local ones once the training set reaches 40 series.
- Table 2: size-matched diverse global model beats group-specific model for most groups, e.g. China 2.291 vs 2.287 with 3469 stocks, Financials 2.215 vs 2.169 with 1202 stocks; Japan is reversed, 1.950 vs 1.951.
- Table 3 (average over 11,771 stocks): NLL GARCH 2.259, GJR 2.253, EGARCH 2.247, local LSTM 2.278, universal LSTM 2.229; QLoss 1% 0.102, 0.096, 0.094, 0.113 and 0.082; JointLoss 2.5% 3.002, 2.987, 2.973, 3.083 and 2.795.
- Table 4 (MCS inclusion counts): universal LSTM NLL 8794 with mean p-value 0.685, against GARCH 2023 (0.106) and local LSTM 2773 (0.170).
- Training 10,240 local LSTMs takes 1382.4 minutes versus 5.3 minutes for one universal model.
- Table 6 (portfolios): NLL GARCH 1.631, EGARCH 1.622, universal LSTM 1.614; Table 7 universal LSTM NLL inclusion 9151 of 10,000 with mean p-value 0.807.
- Table 5: universal NLL improvement over GARCH 2.362 in 2020 (average std 3.266), 1.546 in 2021, 1.698 in 2022 and 1.030 in 2023 (2.149).
- Temporal importance concentrates in the past four months; observations older than twelve months matter little.

## Stated limitations
- A random-effects GARCH that would allow stock-specific variation is mentioned but not pursued
- Future work suggested on mixing asset classes

## Stated future work
- Combine financial series across asset classes
- Random-effects or partially pooled GARCH coupled with global training

## Claims and support
- Local NNs underperform GARCH on average | application | Table 1, Table 3
- Global GARCH degrades as more series are pooled while global NNs improve | application | Figures 2 and 3, Table A.3
- Diverse training sets beat homogeneous groups of the same size | application | Table 2
- Universal LSTM with 12 months of input beats local baselines for stocks and portfolios, significantly | application | Tables 3, 4, 6, 7
- Global NN learns leverage effect and is robust to outliers | application | news impact curve, one artificial outlier in one stock
- Stocks can be treated as homogeneous for NN modelling | argument | inferred from zero-shot gains
- Global NNs forecast newly listed stocks well | argument | inferred from unseen stocks with long histories

## Reader notes
- [reader note] Text says the LSTM beats GARCH in 34% of stocks; Table 1 prints 32%. Table 1 NLL for local GARCH is 2.261 and local LSTM 2.266 but Table 3 gives 2.259 and 2.278 for the same 11,771 stocks (expanding windows versus a fixed fit), and the paper does not say why they differ.
- [reader note] Claims of 'statistically significant' improvements rest on average losses and per-stock Model Confidence Set counts; no standard error of the average loss difference is given. All stocks share the same test dates, so cross-sectional dependence from common market shocks makes the effective sample far below 11,771 (Driscoll and Kraay 1998; Diebold and Mariano 1995 is single series).
- [reader note] 11,771 stocks times five losses are tested at 5% in the MCS with no multiplicity control, and inclusion counts are not independent across stocks.
- [reader note] The comparison is not like for like: econometric baselines are refit daily on all history, the universal LSTM is fixed with 252 days of input, and the Gaussian NLL training loss is also the headline metric. The GARCH baseline is not allowed any partial pooling or stock-specific correction, so the heterogeneity explanation for global GARCH failure is not separated from the lack of a hierarchical benchmark (cf. Hansen and Lunde 2005 who find GARCH(1,1) hard to beat).
- [reader note] Data scaling curves use one training draw per size and one seed (no spread shown); differences such as Japan 1.950 vs 1.951 in Table 2 cannot be read without variability.
- [reader note] The claim for newly listed stocks is inferred from stocks that satisfy the 1,260-observation training requirement; real IPOs and delistings are excluded (survivorship and selection).
- [reader note] Table 5 mixes validation years 2020 and 2021 with test years, and the column called percentage NLL improvement shows values of the same order as the levels; the definition is unclear. The outlier analysis is a single injected shock in one stock.
- [reader note] Survey use: the method is a pooled recurrent predictor trained on many related short series, close to the small-area time-series forecasting and nowcasting setting, but the target series there are direct estimates with sampling error, not exact returns.
