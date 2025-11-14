import numpy as np
import pandas as pd
import plotly.express as px
import matplotlib.pyplot as plt
import seaborn as sns

pd.options.display.float_format = '{:,.2f}'.format

# TODO Load the Data
df_hh_income = pd.read_csv('Median_Household_Income_2015.csv', encoding="ISO-8859-1")
df_pct_poverty = pd.read_csv('Pct_People_Below_Poverty_Level.csv', encoding="ISO-8859-1")
df_pct_completed_hs = pd.read_csv('Pct_Over_25_Completed_High_School.csv', encoding="ISO-8859-1")
df_share_race_city = pd.read_csv('Share_of_Race_By_City.csv', encoding="ISO-8859-1")
df_fatalities = pd.read_csv('Deaths_by_Police_US.csv', encoding="ISO-8859-1")

# TODO Preliminary Data Exploration
print(f"Shape of the data df_hh_income:\n{df_hh_income.shape}\n")
print(f"Columns name of the data:\n{df_hh_income.columns}\n")
print(f"Are there any NaN values:\n{df_hh_income.isna().values.any()}\n")
if df_hh_income.isna().values.any():
    for column in df_hh_income:
        print(f'Missing values for {column}\n{df_hh_income[column].isna().values.any()}\n')
    df_hh_income.fillna(0, inplace=True)
print(f"Are there any duplicate values:\n{df_hh_income.duplicated().values.any()}\n")

print(f"Shape of the data df_pct_poverty:\n{df_pct_poverty.shape}\n")
print(f"Columns name of the data:\n{df_pct_poverty.columns}\n")
print(f"Are there any NaN values:\n{df_pct_poverty.isna().values.any()}\n")
if df_pct_poverty.isna().values.any():
    for column in df_pct_poverty:
        print(f'Missing values for {column}\n{df_pct_poverty[column].isna().values.any()}\n')
    df_pct_poverty.fillna(0, inplace=True)
print(f"Are there any duplicate values:\n{df_pct_poverty.duplicated().values.any()}\n")

print(f"Shape of the data df_pct_completed_hs:\n{df_pct_completed_hs.shape}\n")
print(f"Columns name of the data:\n{df_pct_completed_hs.columns}\n")
print(f"Are there any NaN values:\n{df_pct_completed_hs.isna().values.any()}\n")
if df_pct_completed_hs.isna().values.any():
    for column in df_pct_completed_hs:
        print(f'Missing values for {column}\n{df_pct_completed_hs[column].isna().values.any()}\n')
    df_pct_completed_hs.fillna(0, inplace=True)
print(f"Are there any duplicate values:\n{df_pct_completed_hs.duplicated().values.any()}\n")

print(f"Shape of the data df_share_race_city:\n{df_share_race_city.shape}\n")
print(f"Columns name of the data:\n{df_share_race_city.columns}\n")
print(f"Are there any NaN values:\n{df_share_race_city.isna().values.any()}\n")
if df_share_race_city.isna().values.any():
    for column in df_share_race_city:
        print(f'Missing values for {column}\n{df_share_race_city[column].isna().values.any()}\n')
    df_share_race_city.fillna(0, inplace=True)
print(f"Are there any duplicate values:\n{df_share_race_city.duplicated().values.any()}\n")

print(f"Shape of the data df_fatalities:\n{df_fatalities.shape}\n")
print(f"Columns name of the data:\n{df_fatalities.columns}\n")
print(f"Are there any NaN values:\n{df_fatalities.isna().values.any()}\n")
if df_fatalities.isna().values.any():
    for column in df_fatalities:
        print(f'Missing values for {column}\n{df_fatalities[column].isna().values.any()}\n')
    df_fatalities.fillna(0, inplace=True)
print(f"Are there any duplicate values:\n{df_fatalities.duplicated().values.any()}\n")

# TODO Chart the Poverty Rate in each US State
print(f"Check the type of the columns:\n{df_pct_poverty.dtypes}\n")
print(f"Check the type in the column poverty_rate:\n{type(df_pct_poverty["poverty_rate"].iloc[0])}\n")
df_pct_poverty["poverty_rate"] = df_pct_poverty["poverty_rate"].astype(str).str.replace("-", "0")
df_pct_poverty["poverty_rate"] = pd.to_numeric(df_pct_poverty["poverty_rate"])
df_poverty_rate = df_pct_poverty.groupby(["Geographic Area"], as_index=False).agg({"poverty_rate": pd.Series.mean})
# df_poverty_rate = df_poverty_rate.sort_values(by="poverty_rate", ascending=False) # this line should un not be commented when the user what a better displayed of the plot

plt.figure(figsize=(16, 8))
plt.bar(x=df_poverty_rate["Geographic Area"],
        height=df_poverty_rate["poverty_rate"],
        width=0.6)
plt.xlabel("Geographic Area (US State)")
plt.ylabel("Poverty Rate (Mean)")
plt.title("Poverty Rate in US State")
plt.tight_layout()
plt.show()

# TODO Chart the High School Graduation Rate by US State
print(f"Check the type of the columns:\n{df_pct_completed_hs.dtypes}\n")
print(f"Check the type in the column percent_completed_hs:\n{type(df_pct_completed_hs["percent_completed_hs"].iloc[0])}\n")
df_pct_completed_hs["percent_completed_hs"] = df_pct_completed_hs["percent_completed_hs"].astype(str).str.replace("-",
                                                                                                                  "0")
df_pct_completed_hs["percent_completed_hs"] = pd.to_numeric(df_pct_completed_hs["percent_completed_hs"])
df_hs = df_pct_completed_hs.groupby(["Geographic Area"], as_index=False).agg({"percent_completed_hs": pd.Series.mean})
# df_hs = df_hs.sort_values(by="percent_completed_hs", ascending=False) # this line should un not be commented when the user what a better displayed of the plot

plt.figure(figsize=(16, 8))
plt.bar(x=df_hs["Geographic Area"],
        height=df_hs["percent_completed_hs"],
        width=0.6)
plt.xlabel("Geographic Area (US State)")
plt.ylabel("High School Graduation Rate (Mean)")
plt.title("High School Graduation Rate by US State")
plt.tight_layout()
plt.show()

# TODO Visualise the Relationship between Poverty Rates and High School Graduation Rates
plt.figure(figsize=(16, 8))
ax1 = plt.gca()  # current axes
ax2 = ax1.twinx()
ax1.set_xlabel("Geographic Area (US State)")
ax1.set_ylabel("Poverty Rate (Mean)", color="blue", fontsize=14)
ax2.set_ylabel("High School Graduation Rate (Mean)", color="red", fontsize=14)
plt.title("Relationship between Poverty Rates and High School Graduation Rates")
ax1.plot(df_poverty_rate["Geographic Area"], df_poverty_rate["poverty_rate"], color="blue", linestyle="-.")
ax2.plot(df_hs["Geographic Area"], df_hs["percent_completed_hs"], color="red")
plt.tight_layout()
plt.show()

df_poverty_hs = pd.merge(df_poverty_rate, df_hs, on="Geographic Area")

with sns.axes_style("darkgrid"):
    sns.jointplot(data=df_poverty_hs,
                  x="poverty_rate",
                  y="percent_completed_hs",
                  height=8,
                  kind="kde",
                  joint_kws={"alpha": 0.4},
                  )
    plt.xlabel("Poverty Rate (Mean)")
    plt.ylabel("High School Graduation Rate (Mean)")
    plt.title("Relationship between Poverty Rates and High School Graduation Rates")
    plt.tight_layout()
    plt.show()

with sns.axes_style("whitegrid"):
    sns.lmplot(data=df_poverty_hs,
               x="poverty_rate",
               y="percent_completed_hs",
               # hue="Geographic Area",
               aspect=2,
               scatter_kws={'alpha': 0.5},
               line_kws={'linewidth': 5},
               )
    plt.xlabel("Poverty Rate (Mean)")
    plt.ylabel("High School Graduation Rate (Mean)")
    plt.title("Relationship between Poverty Rates and High School Graduation Rates")
    plt.tight_layout()
    plt.show()

with sns.axes_style("whitegrid"):
    sns.regplot(data=df_poverty_hs,
                x="poverty_rate",
                y="percent_completed_hs",
                scatter_kws={'alpha': 0.4},
                line_kws={'color': 'black'})
    plt.xlabel("Poverty Rate (Mean)")
    plt.ylabel("High School Graduation Rate (Mean)")
    plt.title("Relationship between Poverty Rates and High School Graduation Rates")
    plt.tight_layout()
    plt.show()

# TODO Bar Chart with Subsections Showing the Racial Makeup of Each US State
print(f"Check the type of the columns:\n{df_share_race_city.dtypes}\n")
df_share_race_city["share_white"] = df_share_race_city["share_white"].astype(str).str.replace("(X)", "0")
df_share_race_city["share_white"] = pd.to_numeric(df_share_race_city["share_white"])
df_share_race_city["share_black"] = df_share_race_city["share_black"].astype(str).str.replace("(X)", "0")
df_share_race_city["share_black"] = pd.to_numeric(df_share_race_city["share_black"])
df_share_race_city["share_native_american"] = df_share_race_city["share_native_american"].astype(str).str.replace("(X)","0")
df_share_race_city["share_native_american"] = pd.to_numeric(df_share_race_city["share_native_american"])
df_share_race_city["share_asian"] = df_share_race_city["share_asian"].astype(str).str.replace("(X)", "0")
df_share_race_city["share_asian"] = pd.to_numeric(df_share_race_city["share_asian"])
df_share_race_city["share_hispanic"] = df_share_race_city["share_hispanic"].astype(str).str.replace("(X)", "0")
df_share_race_city["share_hispanic"] = pd.to_numeric(df_share_race_city["share_hispanic"])
df_racial = df_share_race_city.groupby(["Geographic area"], as_index=False).agg(
                                                                {"share_white": pd.Series.mean,
                                                                 "share_black": pd.Series.mean,
                                                                 "share_native_american": pd.Series.mean,
                                                                 "share_asian": pd.Series.mean,
                                                                 "share_hispanic": pd.Series.mean})

x = np.arange(len(df_racial))
width = 0.15
multiplier = 0

fig, ax = plt.subplots(layout='constrained')

for attribute, measurement in df_racial.iloc[:, 1:].items():
    offset = width * multiplier
    rects = ax.bar(x + offset, measurement, width, label=attribute)
    ax.bar_label(rects, padding=3)
    multiplier += 1

ax.set_xticks(x + width)
ax.set_ylabel("Values (Mean)")
ax.set_xticklabels(df_racial["Geographic area"])
ax.legend()
plt.title("Subsections Showing the Racial Makeup of Each US State")
plt.show()

# TODO Donut Chart by of People Killed by Race
df_fatalities["race"] = df_fatalities["race"].str.upper()
df_fatalities["age"] = pd.to_numeric(df_fatalities["age"], errors="coerce")
df_fatalities = df_fatalities[df_fatalities["age"] > 0]

df_killed_by_race = df_fatalities["race"].value_counts()
fig = px.pie(labels=df_killed_by_race.index, values=df_killed_by_race.values, title="Killed by Race", names=df_killed_by_race.index, hole=0.5)
fig.update_traces(textposition='inside', textfont_size=15, textinfo='percent')
fig.show()

# TODO Chart Comparing the Total Number of Deaths of Men and Women
df_killed_by_gender = df_fatalities["gender"].value_counts()
fig = px.pie(labels=df_killed_by_gender.index, values=df_killed_by_gender.values, title="Killed by Gender", names=df_killed_by_gender.index, hole=0.5)
fig.update_traces(textposition='inside', textfont_size=15, textinfo='percent')
fig.show()

# TODO Box Plot Showing the Age and Manner of Death
with sns.axes_style("whitegrid"):
    sns.boxplot(data=df_fatalities,
                x="manner_of_death",
                y="age",
                hue="gender",
                palette="pastel",
                legend=True,
                )
    plt.xlabel("Manner of death")
    plt.ylabel("Age")
    plt.title("Showing the Age and Manner of Death")
    plt.tight_layout()
    plt.show()

# TODO People Armed?
df_armed = df_fatalities["armed"].value_counts()
fig = px.pie(labels=df_armed.index, values=df_armed.values, title="People Armed", names=df_armed.index)
fig.update_traces(textposition='inside', textfont_size=15, textinfo='percent')
fig.show()

# TODO How Old Were the People Killed?
print(f"Mean of the age of people that were killed:\n{round((df_fatalities['age'] < 25).mean() * 100, 2)}\n")

with sns.axes_style("whitegrid"):
    sns.histplot(data=df_fatalities,
                x="age",
                kde=True,
                )
    plt.xlabel("Age")
    plt.ylabel("Value")
    plt.title("Distribution of ages of the people killed by police")
    plt.tight_layout()
    plt.show()

df_race_w = df_fatalities[df_fatalities["race"] == "W"]

with sns.axes_style("whitegrid"):
    sns.histplot(data=df_race_w,
                x="age",
                kde=True,
                )
    plt.xlabel("Age")
    plt.ylabel("Value")
    plt.title("Distribution of race 'W' of the people killed by police")
    plt.tight_layout()
    plt.show()

df_race_b = df_fatalities[df_fatalities["race"] == "B"]

with sns.axes_style("whitegrid"):
    sns.histplot(data=df_race_b,
                x="age",
                kde=True,
                )
    plt.xlabel("Age")
    plt.ylabel("Value")
    plt.title("Distribution of race 'B' of the people killed by police")
    plt.tight_layout()
    plt.show()

df_race_h = df_fatalities[df_fatalities["race"] == "H"]

with sns.axes_style("whitegrid"):
    sns.histplot(data=df_race_h,
                x="age",
                kde=True,
                )
    plt.xlabel("Age")
    plt.ylabel("Value")
    plt.title("Distribution of race 'H' of the people killed by police")
    plt.tight_layout()
    plt.show()

df_race_a = df_fatalities[df_fatalities["race"] == "A"]

with sns.axes_style("whitegrid"):
    sns.histplot(data=df_race_a,
                x="age",
                kde=True,
                )
    plt.xlabel("Age")
    plt.ylabel("Value")
    plt.title("Distribution of race 'A' of the people killed by police")
    plt.tight_layout()
    plt.show()

df_race_n = df_fatalities[df_fatalities["race"] == "N"]

with sns.axes_style("whitegrid"):
    sns.histplot(data=df_race_n,
                x="age",
                kde=True,
                )
    plt.xlabel("Age")
    plt.ylabel("Value")
    plt.title("Distribution of race 'N' of the people killed by police")
    plt.tight_layout()
    plt.show()

df_race_o = df_fatalities[df_fatalities["race"] == "O"]
with sns.axes_style("whitegrid"):
    sns.histplot(data=df_race_n,
                x="age",
                kde=True,
                )
    plt.xlabel("Age")
    plt.ylabel("Value")
    plt.title("Distribution of race 'O' of the people killed by police")
    plt.tight_layout()
    plt.show()

# TODO Mental Illness and Police Killings
df_mental_illness = df_fatalities["signs_of_mental_illness"].value_counts()
fig = px.pie(labels=df_mental_illness.index, values=df_mental_illness.values, title="Mental Illness", names=df_mental_illness.index)
fig.update_traces(textposition='inside', textfont_size=15, textinfo='percent')
fig.show()

# TODO Chart ranking the top 10 cities with the most police killings
df_fatalities["city_full"] = df_fatalities["city"].str.strip() + ", " + df_fatalities["state"].str.strip()
df_cities = df_fatalities["city_full"].value_counts(ascending=False).head(10)
df_cities.index = df_cities.index.str.split(",").str[0]

fig = px.pie(labels=df_cities.index, values=df_cities.values, title="The top 10 cities with the most police killings", names=df_cities.index)
fig.update_traces(textposition='inside', textfont_size=15, textinfo='percent')
fig.show()

# TODO Rate of Death by Race
df_share_race_city["city_full"] = (df_share_race_city["City"].str.replace("city", "").str.replace("CDP", "").str.replace("town", "").str.strip() +
                                   ", " + df_share_race_city["Geographic area"].str.strip())
df_state_city = df_fatalities["city_full"].value_counts(ascending=False).head(10)
df_top_cities = df_share_race_city[df_share_race_city["city_full"].isin(df_state_city.index)]

x = np.arange(len(df_top_cities))
width = 0.15
multiplier = 0

fig, ax = plt.subplots(layout='constrained')

for attribute, measurement in df_top_cities.iloc[:, 2:-1].items():
    offset = width * multiplier
    rects = ax.bar(x + offset, measurement, width, label=attribute)
    ax.bar_label(rects, padding=3)
    multiplier += 1

ax.set_xticks(x + width)
ax.set_xlabel("Cities")
ax.set_ylabel("Values (Mean)")
ax.set_xticklabels(df_top_cities["city_full"])
ax.legend()
plt.title("Subsections Showing the Racial Makeup in the Top 10 Cities")
plt.show()

# TODO Choropleth Map of Police Killings by US State
df_states = df_fatalities.groupby(["state"], as_index=False).size()

us_map = px.choropleth(df_states,
                       locations="state",
                       locationmode="USA-states",
                       color="size",
                       scope="usa",
                       color_continuous_scale=px.colors.sequential.matter,
                       title="Map of Police Killings by US State")
us_map.show()

# TODO Number of Police Killings Over Time
print(f"Check the type in the column date:\n{type(df_fatalities["date"].iloc[0])}")
df_fatalities["date"] = pd.to_datetime(df_fatalities["date"], errors="coerce")
print(f"Check the type in the column date:\n{type(df_fatalities["date"].iloc[0])}")

df_fatalities["month"] = df_fatalities["date"].dt.to_period('M') # convert 2016-01-25 into 2016-01
df_date_deaths = df_fatalities["month"].value_counts().reset_index()
df_date_deaths["month"] = df_date_deaths["month"].astype(str) # convert into str
df_date_deaths.sort_values(by="month", inplace=True)

plt.figure(figsize=(16, 8))
plt.bar(x=df_date_deaths["month"],
        height=df_date_deaths["count"])
plt.xticks(rotation=60)
plt.xlabel("Date")
plt.ylabel("Value")
plt.title("Number of Police Killings Over Time")
plt.tight_layout()
plt.show()
