# Choreography creation practice
# Data Analysis
## Assignment Brief

This project is part of the Data Centric Programming module. It involves collecting an original dataset through personal observation, storing and validating the data, analysing it with Python, and developing an interactive application to explore the results.

The dataset for this project will be collected manually. No downloaded, scraped, AI-generated, or retrospectively estimated data will be used.


## Questions

The project aims to investigate my personal choreography creation process and explore the possible relationship between music and creative activity.

The main research questions are:

1) Which location has the highest number of choreography sessions?
2) Does the use of music relate to the creativity rating?
3) Which dance genres have the highest average creativity ratings?
4) Which days of the week have the highest average number of ideas created?
5) Is there a relationship between session duration and the number of ideas created?
6) How does the number of ideas created per hour differ between locations?

These questions will guide the data collection and analysis. The conclusions will be based on the observations collected throughout the semester.

## Data Dictionary

The dataset was collected through my personal observations of my choreography practice between 24th of October and 1st of December. Each row represents a choreography session or a day when no session took place. The data was recorder manually. 
| Column | Data type | Description | Measurement method |
|---|---|---|---|
| `date` | DATE | Date of the session | Recorded on the day of the session |
| `duration_minutes` | INTEGER | Duration of the session in minutes | Measured using a stopwatch |
| `music` | TEXT | Whether music was used (`yes` or `no`) | Recorded after the session |
| `music_genre` | TEXT | Genre of music used, or `none` | Recorded based on the music played |
| `location` | TEXT | Location where the session took place | Recorded after the session |
| `ideas_created` | INTEGER | Number of new movements or sequences created | Counted using a consistent counting rule |
| `creativity_rating` | INTEGER | Subjective creativity rating from 1 to 5 | Self-assessed immediately after the session |

Days without choreography sessions have been recorded in the csv using 'none' values. These records are skipped when the database is loaded because they don't represent actual sessions.
## Data Collection Rules
I will record each session on the day it takes place.
I will measure session duration using my phone.
I will use the same definition of a new movement or sequence throughout the project.
When music is not used, `music_genre` will be recorded as `none`.
Missing observations will not be invented or reconstructed later.
Data types, missing values and invalid values will be checked when the data is loaded into the database.

## Description of the Project
The project focuses on collecting and analysing my own choreography practice data.
The main purpose is to investigate how different factors such as session duration,music,location and day of the week relate to the number of ideas created and my personal creativity ratings.
Collected data is stored in csv file and loaded into sqlite db using python. sql queries are used to explore the dataset while pandas is used for further analysis. Mathplotlib is used to create graphs that help visualise patterns in the data. The project includes a menu that allows the user to view sessions,search by date, add new sessions, delete existing ones, and display graphs as well.

## Instructions for Use
#Requirements:
Python 3.
(pandas,matplotlib,csv,datetime)

## Menu options
| Option | Function |
|---|---|
| 1 | Display average creativity rating and session duration |
| 2 | Find choreography sessions by date |
| 3 | Display averages grouped by location, music or music genre |
| 4 | Choose a graph |
| 5 | Add a new choreography session |
| 6 | Delete an existing session |
| 7 | Exit |
## How it works?
1. Data loading
The program reads the CSV file using csv.DictReader. Each row is checked before being inserted into the database.

2. Data validation
The validate_row() function checks:

Date format and whether the date is in the future.
Whether duration is a positive integer.
Whether music is recorded as yes or no.
Whether genre and location fields are filled in.
Whether the number of ideas is a non-negative integer.
Whether the creativity rating is between 0 and 10.
Invalid rows are not inserted into the database. Days without a session are counted separately.

4. Database
SQLite is used to store valid choreography sessions. SQL queries use SELECT, WHERE, GROUP BY, COUNT(), AVG() and ORDER BY to retrieve and summarise information.
The CSV file is the main source of data. The database is cleared and reloaded from the CSV when the program starts.

5. Pandas analysis
Pandas loads the SQL table into a DataFrame.

The analysis includes:

Calculating average session duration and creativity ratings.
Counting sessions by location and music genre using value_counts().
Grouping sessions by location, music and genre using groupby().
Filtering sessions based on duration.
Converting dates into datetime values.
Calculating ideas created per hour.
Extracting weekdays from session dates.

6. Data visualisation

Matplotlib is used to create six graphs:

Average creativity rating by genre (bar chart).
Ideas created over time (line chart).
Average ideas created by weekday (bar chart).
Distribution of creativity ratings (histogram).
Ideas created and creativity rating (scatter plot).
Comparison of session counts and average creativity ratings by genre (two bar charts using subplots).
The graphs can be selected from the interactive menu and are saved as PNG files.

### Charts

![Average creativity rating by genre](choreography_project/chart_genre.png)
![Ideas created over time](choreography_project/chart_time.png)
![Average ideas by weekday](choreography_project/chart_weekday.png)
![Distribution of creativity ratings](choreography_project/chart_rating.png)
![Ideas and creativity rating](choreography_project/chart_scatter.png)
![Genre comparison](choreography_project/chart_comparison.png)

## Findings
The analysis of the collected observations shows several interesting patterns:

Location: Home is the most frequently recorded location. However, sessions at F2Centre are generally much longer and have a higher average number of ideas per session.

Ideas per hour: Home sessions have a higher average number of ideas per hour than F2Centre sessions. This may partly be related to the shorter duration of home sessions.

Music: Sessions recorded with music have a slightly higher average creativity rating than sessions without music. However, the difference is small and does not demonstrate that music causes higher creativity.

Music genre: Pop has a higher average creativity rating than the other categories with multiple observations in the current dataset. Hip-hop is the most frequently recorded category.

Weekdays: Saturday, Monday and Friday show relatively high average numbers of ideas per session in the collected observations.

Session duration: Longer sessions often contain more ideas, but duration alone does not explain the creativity rating.

## What I'm most proud of:
I am most proud of collecting my own data based on something I regularly do and turning it into a working data analysis project. I also like that the project includes the complete process: collecting observations, validating the data, storing it in a database, analysing it and presenting the results through graphs. Another part I am proud of is the interactive menu, because it allows the user to explore the data and add or delete sessions instead of only displaying fixed results.

## What I learned
During this assignment, I learned how to work with CSV files and SQLite databases together.
I improved my understanding of SQL queries, especially GROUP BY, COUNT() and AVG().
I also learned how to use Pandas to analyse a dataset, filter rows, group values and create new calculated columns.
Using Matplotlib helped me understand how different types of graphs can reveal patterns that are not immediately obvious when looking at raw data.
Most importantly, I learned how to work with my own collected data and how to turn observations into meaningful questions and findings.

## AI assistance
ChatGPT was used to help review and debug parts of the Python code, explain programming concepts and assist me with README documentation. All dataset observations were collected manually by me. I reviewed the suggested changes and am responsible for understanding and presenting the final project.
