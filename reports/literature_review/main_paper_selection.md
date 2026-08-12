# Main Paper Selection

## 1. Selection criteria

The main paper is selected using six criteria:

- Topic relevance: the paper directly studies minimum wages and labor-market outcomes.
- Formal/informal relevance: the paper distinguishes between formal and informal sectors or examines outcomes related to informal employment or self-employment.
- Data clarity: the paper clearly documents its data sources, study period, unit of observation, and variable construction.
- Method and identification strength: the paper has a transparent identification strategy, preferably a difference-in-differences or event-style shock design, or a clearly specified fixed-effects framework.
- Journal ranking: journal articles with a verifiable ranking are preferred; no quartile is assigned to working papers.
- Data and replication feasibility: replication data or code are potentially accessible, or the empirical pipeline can inform a feasible backtest or extension.

## 2. Candidate papers

| paper | country | paper type | journal/Q | data | method | relevance | role in our project |
|---|---|---|---|---|---|---|---|
| Pérez Pérez (2020), "The Minimum Wage in Formal and Informal Sectors: Evidence from an Inflation Shock" | Colombia | Peer-reviewed journal article | World Development; Q1 by current SCImago/Scopus-based ranking checked through SCImago/secondary index pages | Colombia National Household Survey (ENH), 1996q2-2000q2; 7 main cities; minimum wage/CPI/GDP data | Difference-in-Differences with continuous treatment intensity; RIF/unconditional quantile regression; city-industry blocks | Very high: minimum wage, formal/informal sectors, inflation shock, employment and wage outcomes | Main academic/method benchmark |
| Nguyen Cuong Viet (2023/2025), "The Impact of Minimum Wages on Employment: Evidence from a Lower Middle-Income Country" | Vietnam | 2023 GLO Discussion Paper; 2025 journal article | 2025 version in The Developing Economies; Q needs separate final verification | Vietnam annual Labor Force Surveys, 2012-2020; district minimum wage data | Fixed effects with district/province-year controls | Very high for Vietnam data and recent minimum wage policy; less direct on informal_rate outcome | Vietnam data/method benchmark |
| Del Carpio et al. (2013/2018 MPRA), "The Impact of Minimum Wages on Employment, Wages and Welfare: The Case of Vietnam" | Vietnam | MPRA/RePEc working paper version | No journal/Q ranking assigned to the MPRA version unless a journal version is found | Vietnam Enterprise Survey and VHLSS, 2006, 2008, 2010 | OLS, province fixed effects, district fixed effects, firm fixed effects | High for the Vietnam context, real minimum wage construction, and employment, self-employment, and welfare channels | Vietnam contextual and literature benchmark |
| Chernozhukov et al. (2018), "Double/debiased machine learning for treatment and structural parameters" | General methodology | Peer-reviewed journal article | Econometrics Journal; Q ranking not central for topic role | Methodological paper with empirical examples | DML, Neyman orthogonality, cross-fitting | Important for DML logic, but not a minimum wage/informality application | DML methodology reference |
| Comola and de Mello (2009), "How does decentralized minimum wage setting affect employment and informality?" | Indonesia | OECD working paper/report | No journal/Q assigned for working paper/report version | Sakernas, Susenas, industrial data; district panel, 1996-2004 | Fixed effects/SUR; Kaitz index | Very relevant for developing-country informality and decentralized minimum wage | Comparative developing-country benchmark |
| Lemos (2009), "Minimum wage effects in a developing country" | Brazil | Journal article | Labour Economics; Q needs final verification | Brazilian regional/monthly labor data | Reduced-form wage/employment equations with regional/time FE | Relevant because Brazil has large informal sector and minimum wage spillovers | Formal/informal developing-country benchmark |
| Dinkelman and Ranchhod (2012), "Evidence on the impact of minimum wage laws in an informal sector" | South Africa | Journal article | Journal of Development Economics; Q1 by common development-economics ranking, final Q check recommended | Domestic worker data around policy extension | Quasi-experimental policy evaluation | Strong informality-focused benchmark | Informal-sector policy benchmark |
| Cengiz et al. (2019), "The effect of minimum wages on low-wage jobs" | United States | Journal article | Quarterly Journal of Economics; Q1/top economics journal | 138 state minimum wage changes, 1979-2016 | Difference-in-Differences/distributional bunching approach | Strong method benchmark for distributional employment effects, less relevant for informality | Distributional/event-study benchmark |

Sources checked for the selected paper include the author page, IDEAS/RePEc, the DOI page, and SCImago/Scopus-based ranking pages. The exact Q label should be rechecked once more through the university/library database before final submission because quartiles can vary by year and category.

## 3. Selected main paper

Pérez Pérez (2020) is selected as the main academic and methodological benchmark.

The selection is based on the following considerations:

- The topic is closely aligned with the project: the paper estimates minimum wage effects on formal wages, informal wages, and employment.
- It directly examines formal and informal labor markets, whereas the present project focuses on informal employment.
- Its identification strategy is stronger than that of many background studies because it exploits an inflation forecast error in 1999 that generated an unexpected increase in the real minimum wage.
- Treatment is measured as minimum wage incidence across city-industry cells, which is conceptually close to the continuous-treatment framework used in this project.
- The article was published in *World Development*, has a clear DOI, and provides a replication link through the author's website.
- The authors state the study's limitations carefully, making it a useful benchmark for the cautious interpretation required here.

## 4. Role of Vietnam papers

Nguyen Cuong Viet (2023 GLO; 2025 journal version) is retained as the Vietnam data and methods benchmark. The study uses Labor Force Surveys from 2012 to 2020 and local minimum wage data, making it highly relevant to Vietnam's recent policy setting. Its main outcomes, however, are employment, monthly wage earnings, working hours, and hourly earnings rather than the province-year `informal_rate` examined in this project.

Del Carpio et al. is retained as the main benchmark for the Vietnamese institutional and empirical context. The study is important because it examines minimum wages in Vietnam through wage employment, informal contracts, self-employment, and welfare channels. If only the MPRA/RePEc working-paper version can be verified, it should not be assigned a Q1/Q2 label or selected as the main paper under the journal-ranking criterion.

## 5. Final decision

The final selection is:

- Main paper: Pérez Pérez (2020), *World Development*, as the academic and methodological benchmark.
- Vietnam benchmark: Nguyen Cuong Viet (2023/2025), as the benchmark for recent Vietnamese data and fixed-effects methods.
- Vietnam context paper: Del Carpio et al., as the institutional and literature benchmark, particularly for real minimum wage construction and the employment, self-employment, and welfare channels.

The present project does not directly replicate the Colombian study or compare coefficient magnitudes across the two settings. Instead, it draws on the benchmark paper's treatment of Y, D, and W, its distinction between formal and informal sectors, and its presentation of identification and limitations. These principles are then applied to Vietnamese data for 2018-2024 using FE/TWFE baselines and DML as a flexible-control robustness exercise.
