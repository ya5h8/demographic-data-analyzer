from pathlib import Path
import pandas as pd


def calculate_demographic_data(print_data=True):
    # Read the provided 1994 Census dataset.
    df = pd.read_csv(Path(__file__).with_name("adult.data.csv"))

    # Number of people in each race.
    race_count = df["race"].value_counts()

    # Average age of men.
    average_age_men = round(df.loc[df["sex"] == "Male", "age"].mean(), 1)

    # Percentage with a Bachelor's degree.
    percentage_bachelors = round((df["education"] == "Bachelors").mean() * 100, 1)

    # Advanced education and non-advanced education.
    higher_education = df["education"].isin(["Bachelors", "Masters", "Doctorate"])
    lower_education = ~higher_education

    # Percentage of each education group earning more than 50K.
    higher_education_rich = round(
        (df.loc[higher_education, "salary"] == ">50K").mean() * 100, 1
    )
    lower_education_rich = round(
        (df.loc[lower_education, "salary"] == ">50K").mean() * 100, 1
    )

    # Minimum weekly working hours.
    min_work_hours = df["hours-per-week"].min()

    # Percentage earning more than 50K among minimum-hours workers.
    min_workers = df["hours-per-week"] == min_work_hours
    num_min_workers = min_workers.sum()
    rich_percentage = round(
        (min_workers & (df["salary"] == ">50K")).sum() / num_min_workers * 100, 1
    )

    # Country with the highest percentage earning more than 50K.
    country_percentages = (
        df.assign(is_rich=df["salary"] == ">50K")
        .groupby("native-country")["is_rich"]
        .mean() * 100
    )
    highest_earning_country = country_percentages.idxmax()
    highest_earning_country_percentage = round(country_percentages.max(), 1)

    # Most common occupation among high earners in India.
    top_IN_occupation = df.loc[
        (df["native-country"] == "India") & (df["salary"] == ">50K"),
        "occupation"
    ].value_counts().idxmax()

    # DO NOT MODIFY BELOW THIS LINE

    if print_data:
        print("Number of each race:\n", race_count) 
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"Percentage with higher education that earn >50K: {higher_education_rich}%")
        print(f"Percentage without higher education that earn >50K: {lower_education_rich}%")
        print(f"Min work time: {min_work_hours} hours/week")
        print(f"Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print("Country with highest percentage of rich:", highest_earning_country)
        print(f"Highest percentage of rich people in country: {highest_earning_country_percentage}%")
        print("Top occupations in India:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage':
        highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }
