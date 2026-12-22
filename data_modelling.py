# -*- coding: utf-8 -*-
"""
Created on Thu Oct 28 19:28:36 2021

@author: s_eze
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("data_exploratoryDataAnalysis.csv")

# Steps We are gonna do:
    #choose relevant columnns
    #get dummy data
    #train test split
    #multiple linear regression
    #lasso regression 
        #"reason to doing this: In this dataset is going to be so sparse with all these dummy variablkes that actually helps us normalize" <- Literal Ken Jee words, amen
    #random forest
        #so we'll have a tree based model to compare to our lineal model 
    #Other options not encompassed here:
        #gradient boosted tree
        #support vector regression
    #tune models using GridsearchCV
    #test ensembles
    
######################### choose relevant columnns
# print(df.columns)
# print(df.job_simp)

df_model = df[['avg_salary','Rating','Size','Type of ownership', 'Industry','Sector','Revenue','hourly',
             'employer_provided','job_state','age','python_yn', 'R_yn', 'spark_yn','aws_yn', 'excel_yn', 
             'sql_yn', 'sas_yn', 'd3js_yn','jupyter_yn', 'keras_yn', 'matlab_yn','trifacta_yn',
             'matplotlib_yn', 'pytorch_yn','scikit_yn', 'tensor_yn', 'weka_yn', 'selenium_yn', 'hadoop_yn',
             'tableau_yn', 'bi_yn', 'bigml_yn', 'rapidminer_yn', 'flink_yn','datarobot_yn', 'hana_yn', 
             'mongo_yn', 'minitab_yn','kafka_yn', 'microstrategy_yn', 'google_an_yn', 
             'spss_yn','job_simp', 'seniority','desc_len', 'count_keywords']]
            #'num_comp','same_state'
# df_model_min = [['min_salary','Rating','Size','Type of ownership', 'Industry','Sector','Revenue','hourly',
#              'employer_provided','job_state','age','python_yn', 'R_yn', 'spark_yn','aws_yn', 'excel_yn', 
#              'sql_yn', 'sas_yn', 'd3js_yn', 'julia_yn','jupyter_yn', 'keras_yn', 'matlab_yn', 
#              'matplotlib_yn', 'pytorch_yn','scikit_yn', 'tensor_yn', 'weka_yn', 'selenium_yn', 'hadoop_yn',
#              'tableau_yn', 'bi_yn', 'bigml_yn', 'rapidminer_yn', 'flink_yn','datarobot_yn', 'hana_yn', 
#              'mongo_yn', 'trifacta_yn', 'minitab_yn','kafka_yn', 'microstrategy_yn', 'google_an_yn', 
#              'spss_yn','job_simp','seniority_by_description', 'seniority','desc_len', 'count_keywords']]
# df_model_max = [['max_salary','Rating','Size','Type of ownership', 'Industry','Sector','Revenue','hourly',
#              'employer_provided','job_state','age','python_yn', 'R_yn', 'spark_yn','aws_yn', 'excel_yn', 
#              'sql_yn', 'sas_yn', 'd3js_yn', 'julia_yn','jupyter_yn', 'keras_yn', 'matlab_yn', 
#              'matplotlib_yn', 'pytorch_yn','scikit_yn', 'tensor_yn', 'weka_yn', 'selenium_yn', 'hadoop_yn',
#              'tableau_yn', 'bi_yn', 'bigml_yn', 'rapidminer_yn', 'flink_yn','datarobot_yn', 'hana_yn', 
#              'mongo_yn', 'trifacta_yn', 'minitab_yn','kafka_yn', 'microstrategy_yn', 'google_an_yn', 
#              'spss_yn','job_simp','seniority_by_description', 'seniority','desc_len', 'count_keywords']]
######################### get dummy data
df_dum = pd.get_dummies(df_model)
# df_dum.shape
# df['avg_salary'].max()
######################### train test split
from sklearn.model_selection import train_test_split

X = df_dum.drop('avg_salary', axis=1)
y = df_dum.avg_salary.values
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size = 0.2, random_state=42)

######################### multiple linear regression
import statsmodels.api as sm
X_sm = X = sm.add_constant(X)
model = sm.OLS(y, X_sm)
model.fit().summary()
    #Our R-squared (0.713) is telling us that our model explain the 70% of the variation in glassdoor salaries (it's even a little bit better than Ken Jee's r^2)
    #Now. we focus in comparing p-value, where less than 0.05 means it's significant in our model and let's take a couple look things
        #so Rating is not
        #Cool In Ken Jee's analysis: num_comp -> p-value=0,01 and coef=2.2503 telling that this characteristic is significant, and for each addittional competitor it would add about U$S 2000 to their salary. 
        #Worst in Ken Jee's analysis: he's hourly analysis is wrong (when he recalculated min/max salaries for hourly paid jobs he forgot to re calculate the average column)
            #In fact, hourly is not representant. Employer_Provided is, but idk if this fact is analyticaly important.
        #Python is clearly relevant here. About U$S9K more for those works where python is asked... but this dataset is from 2019/2020. is it still like that????
            #should I repeat this without columns with everything in?
        #Other significant keywords are SAS(+ U$S16k), jupyter(-19k), keras (+24k), almost matplotlib(+16k), pytorch (-14k), SPSS (-17k)
        #description lenght and cout of keywords are NOT gignificant
        #Size: I the company has between 5001 to 10000 employees the salary is likely to be U$S 11 lower.
        #For Public_Companies salary is 11.7K larger
        #Industry: Advertising & Marketing (+14k), Architectural & Engineering Services (-29k), Banks & Credit Unions(-22k), Brokerage Services(+39k), Consulting(+18k), Enterprise Software & Network Solutions(+8k), Investment Banking & Asset Management(+31k), Stock Exchanges(-17k), 
        #Sector: Information Technology(+10k)
        #Revenue: $10+ billion (USD) (+14k), $5 to $10 million (USD) (+31)
        #Job State: CA (+27k), DC (+20k), FL (-16k), IL(+17k), IN (-21k), KS (-17k), LA (-34k), MO (+24k)
        #Job Type Possition: Analyst (-13k), data engineer (+15k), data scientist (+17k),director (+32), machine learning engineer(+36k), manager (-18k), Others (-29k)
        #Seniority: senior(+29k)
        
        
    #LETS COMPARE WITH SKLEARN LINEAR MODEL 
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import cross_val_score
lm = LinearRegression()
lm.fit(X_train, y_train)

cross_val_score(lm, X_train, y_train, scoring = 'neg_mean_absolute_error', cv = 3)

np.mean(cross_val_score(lm, X_train, y_train, scoring = 'neg_mean_absolute_error', cv = 300)) 
    #This gives me soooo different from Ken Jee..... (I think it is because of the average corrections)
    #But this result is expected.
        

######################### lasso regression 
    #choose this model because a normalized model would make sense because of the sparsity of the data 
from sklearn.linear_model import Lasso
lm_l = Lasso() #alpha = 1 by default

cross_val_score(lm_l, X_train, y_train, scoring = 'neg_mean_absolute_error', cv = 3)
np.mean(cross_val_score(lm_l, X_train, y_train, scoring = 'neg_mean_absolute_error', cv = 3)) 
    #really, REALLY better.
    
    
#Let's try more alphas
alpha = []
error = []
for i in range(1,100):
    alpha.append(i/100)
    lml = Lasso(alpha = (i/100))
    error.append(np.mean(cross_val_score(lml, X_train, y_train, scoring = 'neg_mean_absolute_error', cv = 3)))
    
    
plt.plot(alpha,error)


err = tuple(zip(alpha,error))
df_err = pd.DataFrame(err, columns = ['alpha', 'error'])
df_err[df_err.error == max(df_err.error)]
    #here can be seen that the error is still less than previous lasso (about U$S 2k less inaccurate)


lm_l = Lasso(alpha = 0.08)
lm_l.fit(X_train, y_train)
np.mean(cross_val_score(lm_l, X_train, y_train, scoring = 'neg_mean_absolute_error', cv = 3)) 

######################### random forest
    #Same reason to choose this model as Lasso. But it is a little bit more powerfull with a lot of encoded variables 
    #it is expectet that a random forest will work well in this, beacause it is a tree based desition process and there is a lot of zero and one values (what about multicolinearity)
from sklearn.ensemble import RandomForestRegressor

rf = RandomForestRegressor()

cross_val_score(rf, X_train, y_train, scoring = 'neg_mean_absolute_error', cv = 3)
np.mean(cross_val_score(rf, X_train, y_train, scoring = 'neg_mean_absolute_error', cv = 5))
    #EVEN BETTER THAN LASSO


######################### tune models using GridsearchCV
    #let's do a grid search (put in all the parameters that you want and when it run all the models stipts out the one with the best results)
from sklearn.model_selection import GridSearchCV
parameters = {'n_estimators':range(10,300,10), 'criterion' : ('mse', 'mae'), 'max_features' : ('auto', 'sqrt', 'log2')}

gs = GridSearchCV(rf, parameters, scoring = 'neg_mean_absolute_error', cv = 3)
gs.fit(X_train, y_train)

print(gs.best_score_)
    #Even a little better than previous randomForset (at cv = 3, of course)
print(gs.best_estimator_)
    #our best exstimator was 220 with 'sqrt' fearture (is not it interesnting?)
    #second time best estimator is: RandomForestRegressor(criterion='mae', n_estimators=30)? should I determinate a seed?
    



######################### test ensembles
#Ok, let's use this different models to predict the test set data and see if we get similar results
tpred_lm = lm.predict(X_test)
tpred_lml = lm_l.predict(X_test)
tpred_rf = gs.best_estimator_.predict(X_test)

from sklearn.metrics import mean_absolute_error
mean_absolute_error(y_test,tpred_lm)
mean_absolute_error(y_test,tpred_lml)
mean_absolute_error(y_test,tpred_rf)

#Let's try to combine two model to get better results?
mean_absolute_error(y_test,(tpred_lml+tpred_rf)/2) 
    #It logic to get an average.




######################### Productionize a Machine Learning model with Flask and Heroku

import pickle
pickl = {'model': gs.best_estimator_}
pickle.dump( pickl, open( 'model_file' + ".p", "wb" ) )

file_name = "model_file.p"
with open(file_name, 'rb') as pickled:
    data = pickle.load(pickled)
    model = data['model']

# X_test.iloc[1,:]
# X_test.iloc[1,:].values

print(model.predict(X_test.iloc[1,:].values.reshape(1,-1)))
data_imput = list(X_test.iloc[1,:])
print(data_imput )
# model.predict(np.array(list(X_test.iloc[1,:])).reshape(1,-1))[0]

# list(X_test.iloc[1,:])

# 14:50