from sklearn.tree import DecisionTreeRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler
from sklearn.preprocessing import OneHotEncoder
import numpy as np
import pandas as pd

import sklearn

import pickle
from pickle import dump

df_master = pd.read_csv('Final.csv')
df_yield = df_master.copy()

df_yield.drop(['Price (Rs per Quintal)',
               'IRRIGATED AREA (1000 ha)', 'Production (1000 tons)', 'PERCIPITATION (Millimeters)'], axis=1, inplace=True)


df_yield_onehot = pd.get_dummies(df_yield, columns=[
                                 'State Name', 'Dist Name', 'Crop', 'Soil type'], prefix=['State', 'Dist', 'Crop', 'Soil'])

features = df_yield_onehot.loc[:,
                               df_yield_onehot.columns != 'Yield (kg per ha)']
label = df_yield['Yield (kg per ha)']

features = features.drop(['Year'], axis=1)

scaler = MinMaxScaler()
features = scaler.fit_transform(features)

train_data, test_data, train_labels, test_labels = train_test_split(
    features, label, test_size=0.3, random_state=84)


df_yield_onehot = df_yield_onehot.drop(['Year'], axis=1)

test_df = pd.DataFrame(
    test_data, columns=df_yield_onehot.loc[:, df_yield_onehot.columns != 'Yield (kg per ha)'].columns)

stat = test_df[[col for col in test_df.columns if 'State' in col]].stack(
)[test_df[[col for col in test_df.columns if 'State' in col]].stack() > 0]
statlist = list(pd.DataFrame(stat).index.get_level_values(1))
state = [i.split("_")[1] for i in statlist]

dis = test_df[[col for col in test_df.columns if 'Dist' in col]].stack(
)[test_df[[col for col in test_df.columns if 'Dist' in col]].stack() > 0]
dislist = list(pd.DataFrame(dis).index.get_level_values(1))
dist = [i.split("_")[1] for i in dislist]

crp = test_df[[col for col in test_df.columns if 'Crop' in col]].stack(
)[test_df[[col for col in test_df.columns if 'Crop' in col]].stack() > 0]
crplist = list(pd.DataFrame(crp).index.get_level_values(1))
crop = [i.split("_")[1] for i in crplist]

soi = test_df[[col for col in test_df.columns if 'Soil' in col]].stack(
)[test_df[[col for col in test_df.columns if 'Soil' in col]].stack() > 0]
soilist = list(pd.DataFrame(soi).index.get_level_values(1))
soil = [i.split("_")[1] for i in soilist]

test_df.drop([col for col in test_df.columns if 'Crop' in col],
             axis=1, inplace=True)
test_df.drop([col for col in test_df.columns if 'State' in col],
             axis=1, inplace=True)
test_df.drop([col for col in test_df.columns if 'Dist' in col],
             axis=1, inplace=True)
test_df.drop([col for col in test_df.columns if 'Soil' in col],
             axis=1, inplace=True)

test_df['State'] = state
test_df['Crop'] = crop
test_df['Dist'] = dist
test_df['Soil'] = soil


dtr = DecisionTreeRegressor(
    min_samples_split=2, min_samples_leaf=1, splitter='best', random_state=84)
model_dtr = dtr.fit(train_data, train_labels)

filename = 'yield_model.sav'

dump(model_dtr, open(filename, 'wb'))
dump(scaler, open('scaler.pkl', 'wb'))
