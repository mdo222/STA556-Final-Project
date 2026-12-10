# STA556-Final-Project
Documentation: 

Files: winequality-red.csv & wine-quality-white.csv

Source: https://archive.ics.uci.edu/dataset/186/wine+quality

Authors: Paulo Cortez, A. Cerdeira, F. Almeida, T. Matos, & J. Reis

Description: This datasets are public .csv files from UC Irvine's Machine Learning Repository. They are data sets that contain information on physiochemical qualities along with quality scores for red and white wines. These data sets are free to download and can be downloaded through this link: https://archive.ics.uci.edu/dataset/186/wine+quality .

For this analysis, download winequality-red.csv & winequality-white.csv and put it into your data/raw directory.

Project Purpose: 

The purpose of this project is to determine how physiochemical qualities and wine type contribute to the quality score of the wine. The goal is to analyze both types of wine: red and white and fit a linear regression line to this data. This will be done by combining both wine types into a combined data set.  

Data: 

Each wine is a variant of the Portuguese "Vinho Verde" wine. The red wine data set has 1,599 observations and the white wine data set has 4898 observations. The combined wine data set has 6479 observations. The unit of observation is each indidual wine - either red or white. An analysis on correlations between possible numerical predictors and the response will be done in order to find the predictor with the highest correlation with the response. The final variables of interest for this model are alcohol content and wine type. The response variable for this analysis is quality, which is the quality score of each wine. 

Data Limitations: 

In order to protect privacy and prevent logistical issues from occuring, the following categories have been removed from the data set: type of grape, wine brand, selling price of the wine, and any other identifying category. Some of these categories could be beneficial to the analysis, like type of grape, but in order to protect the privacy of the wine manufacturers, these needed to be removed. Another limitation is that the wines that were observed are variants of the Portuguese "Vinho Verde" wine so, this analysis can only be interpretted for this type of wine, not others. 

How to Run the Analysis:
Python Version: 3.14.2
Git Version: 2.56.0

1. Download the winequality-red.csv, winequality-white.csv, and the repository.
2. Use the requirements.txt file to install all necessary packages in your shell: python -m pip install -r requirements.txt
3. Open the notebook titled: final_analysis_report.ipynb
4. Run all cells in order
5. If you would like to look at the datsets, those will be in the data directory. For figures, those will be in the figures directory. For information on the packages used, please look at requirements.txt.


Main Findings: 

When compared to all other physiochemical qualities of the Portuguese "Vinho Verde" wine, alcohol content seemed to have the strongest associated correlation with wine quality score. An analysis betwene red and white wine types show that there was not a statistically significant difference between wine quality and wine type so, wine type was not included in the regression model. After fitting the model, there was a positive relationship between alcohol content and wine quality score. On average, for every 1 percent increase in alchohol content, there was an associated increase of 0.32531 in wine quality score. Model diagnostic plots did not show major departure from the conditions of the simple linear regression model. 


