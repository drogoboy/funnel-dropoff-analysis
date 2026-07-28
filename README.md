# Customer Funnel Drop-off Analysis

## Project Overview

This project analyzes user behavior through a signup and checkout funnel.
The goal is to identify how many users reach each stage, calculate conversion
rates between stages, and find the stage where the highest number of users drop off.

## Funnel Stages

The user journey consists of:

1. Visited Site
2. Signup Started
3. Details Filled
4. Email Verified
5. Purchase Completed

## Objective

- Calculate unique users at each funnel stage
- Calculate stage-to-stage conversion rates
- Identify the biggest drop-off point
- Visualize user movement through the funnel
- Generate insights for improving user conversion

## Technologies Used

- Python
- Pandas
- Matplotlib

## Analysis Approach

1. Loaded event-level user data from CSV.
2. Grouped users based on funnel stages.
3. Counted unique users reaching each stage.
4. Calculated conversion rates between consecutive stages.
5. Calculated user drop-offs at each stage.
6. Automatically identified the largest funnel leakage point.
7. Created a visualization showing user distribution across stages.

## Key Metrics Generated

The analysis produces:

- Funnel stage user counts
- Conversion percentage
- Drop-off count
- Overall conversion rate
- Funnel visualization chart

## Project Files



## Key Finding

The analysis identifies the stage with the highest user drop-off,
helping product teams understand where users experience friction
during the signup or checkout journey.

## Recommendations

Based on the biggest drop-off stage:

- Simplify the user flow at that stage.
- Reduce unnecessary steps.
- Improve user guidance and experience.
- Add features that reduce friction and increase completion rates.

