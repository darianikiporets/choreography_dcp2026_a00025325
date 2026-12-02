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
| `creativity_rating` | INTEGER | Subjective creativity rating from 0 to 10 | Self-assessed immediately after the session |

Days without choreography sessions have been recorded in the csv using 'none' values. These records are skipped when the database is loaded because they don't represent actual sessions.
## Data Collection Rules
I will record each session on the day it takes place.
I will measure session duration using my phone.
I will use the same definition of a new movement or sequence throughout the project.
When music is not used, `music_genre` will be recorded as `none`.
Missing observations will not be invented or reconstructed later.
Data types, missing values and invalid values will be checked when the data is loaded into the database.

## My data collection process
| Date | Collection notes |
|---|---|
| 24 Oct | That day I had dance competitions. I spent so much time dancing, having dance battles, performing, attending dance classes and just having lots of fun. Different music genres were used. I created 28 ideas, which I rated my creativity as 8/10. |
| 25 Oct | I spent 25 minutes practising at home without music. It was a short session, and I created 1 idea. I rated my creativity 2/10. |
| 26 Oct | I had two separate sessions that day. First, I spent 149 minutes practising at F2 Centre with pop music. I created 14 ideas and rated my creativity 8/10. Later, I had another 15-minute session at home without music, where I created 2 more ideas. I rated that session 3/10. |
| 27 Oct | I spent 40 minutes practising at home with hip-hop music. I created 4 ideas and rated my creativity 5/10. |
| 28 Oct | I had two sessions at home. During the first 35-minute session, I practised with hip-hop music and created 4 ideas, rating my creativity 4/10. Later, I spent another 15 minutes practising without music and created 2 additional ideas. I rated that session 3/10. |
| 29 Oct | I did not have a choreography creation session that day, so there was no data to record. |
| 30 Oct | I spent 240 minutes practising at F2 Centre with pop music. I created 19 choreography ideas and rated my creativity 9/10. |
| 31 Oct | I did not have a choreography creation session that day. |
| 1 Nov | I had a short 15-minute session at home without music. I created 3 ideas and rated my creativity 10/10. |
| 2 Nov | I spent 145 minutes practising at F2 Centre with pop music. Despite the relatively long session, I created 5 ideas. I rated my creativity 3/10. |
| 3 Nov | I spent 20 minutes practising at home using TikTok music. I created 2 ideas and rated my creativity 2/10. |
| 4 Nov | I practised at home for 30 minutes with hip-hop music. I created 1 idea and rated my creativity 4/10. |
| 5 Nov | I spent 49 minutes practising at home with street music. I created 7 ideas and rated my creativity 6/10. |
| 6 Nov | I had a 240-minute session at F2 Centre with hip-hop music. I created 3 ideas and rated my creativity 4/10. |
| 7 Nov | I practised hip-hop at home for 35 minutes. I created 4 ideas and rated my creativity 2/10. |
| 8 Nov | I had a very short 8-minute session at home without music. I created 3 ideas and rated my creativity 2/10. |
| 9 Nov | I spent 27 minutes practising at home with hip-hop music. I created 4 ideas and rated my creativity 4/10. |
| 10 Nov | I spent 93 minutes practising at home with street music. I created 5 ideas and rated my creativity 6/10. |
| 11 Nov | I practised hip-hop at home for 30 minutes. I created 4 ideas and rated my creativity 6/10. |
| 12 Nov | I spent 139 minutes practising contemporary dance at home. I created 11 ideas and rated my creativity 6/10. |
| 13 Nov | I had a 240-minute hip-hop session at F2 Centre. I created 4 ideas and rated my creativity 5/10. |
| 14 Nov | I spent 450 minutes dancing with hip-hop music at a hotel. Despite spending a very long time dancing, I did not create any new choreography ideas. I rated my creativity 0/10. |
| 15 Nov | I did not have a choreography creation session that day. |
| 16 Nov | I spent 240 minutes practising contemporary dance at F2 Centre. I created 6 ideas and rated my creativity 3/10. |
| 17 Nov | I had a short 13-minute session at home with street music. I created 3 ideas and rated my creativity 3/10. |
| 18 Nov | I practised hip-hop at home for 35 minutes. I created 3 ideas and rated my creativity 1/10. |
| 19 Nov | I spent 28 minutes practising at home without music. I worked with contemporary dance movements and created 4 ideas. I rated my creativity 2/10. |
| 20 Nov | I had a 240-minute contemporary dance session at F2 Centre. I created 15 ideas and rated my creativity 6/10. |
| 21 Nov | I did not have a choreography creation session that day. |
| 22 Nov | I spent 40 minutes practising at home using TikTok music. I created 4 ideas and rated my creativity 3/10. |
| 23 Nov | I spent 245 minutes practising at F2 Centre with mixed music. I managed to create 27 ideas and rated my creativity 9/10. |
| 24 Nov | I practised contemporary dance at home for 30 minutes. I did not create any new choreography ideas and rated my creativity 0/10. |
| 25 Nov | I spent 26 minutes practising at home with TikTok music. I created 4 ideas and rated my creativity 3/10. |
| 26 Nov | I did not have a choreography creation session that day. |
| 27 Nov | I spent 248 minutes practising hip-hop at F2 Centre. I created 8 ideas and rated my creativity 3/10. |
| 28 Nov | I did not have a choreography creation session that day. |
| 29 Nov | I had an 18-minute session at home using TikTok music. I created 4 ideas and rated my creativity 1/10. |
| 30 Nov | I spent 237 minutes practising hip-hop at F2 Centre. I created 12 ideas and rated my creativity 3/10. |
| 1 Dec | I had two separate sessions at home. During the first 7-minute session, I practised without music and created 3 ideas, rating my creativity 4/10. Later, I spent another 43 minutes practising with TikTok music and created 5 more ideas. I rated my creativity 2/10. |
## Reflection on the Data Collection Process

Collecting data over several weeks helped me observe differences between my choreography sessions. I noticed that session duration and the number of ideas created varied considerably depending on the location and type of practice. One challenge was maintaining consistent measurements, particularly when counting new movements and assessing creativity. I used the same counting approach and a 0to 10 rating scale throughout the project. Some days had no choreography sessions, while other days included multiple sessions. I recorded these separately to avoid losing information or combining observations that represented different activities. This process also showed me that collecting personal data requires consistency and honest recording, especially when results do not match expectations.

## Description of the Project
The project focuses on collecting and analysing my own choreography practice data.
The main purpose is to investigate how different factors such as session duration,music,location and day of the week relate to the number of ideas created and my personal creativity ratings.
Collected data is stored in csv file and loaded into sqlite db using python. sql queries are used to explore the dataset while pandas is used for further analysis. Matplotlib is used to create graphs that help visualise patterns in the data. The project includes a menu that allows the user to view sessions,search by date, add new sessions, delete existing ones, and display graphs as well.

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

![Average creativity rating by genre](chart_genre.png)
![Ideas created over time](chart_time.png)
![Average ideas by weekday](chart_weekday.png)
![Distribution of creativity ratings](chart_rating.png)
![Ideas and creativity rating](chart_scatter.png)
![Genre comparison](chart_comparison.png)

## Findings
The analysis of the collected observations shows several interesting patterns:
1. Location. Home is the most frequent location with 23 sessions, followed by F2Centre with 10. Competitions and hotel have one session each, so they cannot be compared with the others. F2Centre sessions are much longer (about 222 minutes on average vs about 34 at home) and have more ideas per session (11.3 vs 3.6).

2. Music and creativity. Sessions with music have an average rating of 4.18 (28 sessions) and sessions without music 3.71 (7 sessions). The difference is small and the "no music" group is tiny, so this does not show that music causes higher creativity. Note that four "no music" rows have a genre filled in (see Limitations).

3. Genre. Pop has the highest average rating (7.5, 4 sessions). Hip-hop is the most frequent genre (12 sessions) with an average of 3.42. "Different" (1 session) has a rating of 8, and "mixed" (2 sessions) has 5.5, but both have too few sessions to draw conclusions.

4. Weekdays. Saturday (10.7, 3 sessions), Monday (10.0, 7 sessions) and Friday (9.8, 5 sessions) have the highest average number of ideas per session. These days also contain most of the long F2Centre sessions and the competition day, so weekday and location are mixed together.

5. Duration and ideas. The correlation between duration and ideas created is about 0.56, a moderate positive relationship: longer sessions tend to produce more ideas. It is far from perfect, since 240-minute sessions range from 3 to 27 ideas. Duration and rating are only weakly related (about 0.23), and ideas and rating are more strongly related (about 0.67).

6. Ideas per hour. Home sessions produce more ideas per hour than F2Centre sessions. Averaging the rate per session gives 8.5 at home vs 3.1 at F2Centre. Pooling (total ideas divided by total hours) gives 6.4 vs 3.0. The conclusion is the same, but very short sessions (7 to 15 minutes) inflate the first method.
## Limitations of the data
Small sample: 35 sessions in about 5 weeks. Many groups have only 1 to 4 sessions.
Subjective ratings: creativity was self-assessed, so it may drift over time.
Outliers: the 360-minute competition day (28 ideas) and the 450-minute hotel session (0 ideas, rating 0) are unlike normal sessions.
Inconsistent music fields: four rows (1 Nov, 8 Nov, 19 Nov, 1 Dec) have music = no but a genre other than none. 
Mixed factors: location, duration, genre and weekday overlap, so none of these effects can be separated cleanly.
Ideas per hour depends on the calculation method (see Findings).

## What I wrote and what I borrowed
Written by me: all dataset observations, the data collection rules, the project idea and the research questions.
AI assistance (ChatGPT): reviewing and debugging parts of the Python code, explaining programming concepts and assisted with the README. I reviewed every suggested change and I can explain the final code.
Libraries: pandas, matplotlib, and Python's built-in sqlite3, csv and datetime modules.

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
