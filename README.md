# Web Scraping and Exploratory Data Analysis of Books

## Project Overview

This project focuses on collecting book information from the Books to Scrape website using Python web scraping techniques and performing Exploratory Data Analysis (EDA) to identify pricing patterns, customer ratings, and category distributions.

A dataset containing 1,000 books was collected and analysed using Python libraries.

## Objectives

- Extract book information from a website.
- Collect and store data in CSV format.
- Analyse book prices and customer ratings.
- Identify popular book categories.
- Create meaningful data visualizations.
- Generate business insights from the collected data.

## Technologies Used

- Python
- Requests
- BeautifulSoup
- Pandas
- Matplotlib
- Seaborn
- Jupyter Notebook

## Dataset Information

The dataset contains 1,000 book records and 6 columns.

| Column | Description |
|---|---|
| title | Book title |
| price_gbp | Book price in GBP |
| rating | Customer rating |
| in_stock | Stock availability |
| product_url | Product webpage |
| category | Book category |

## Exploratory Data Analysis

### 1. Book Price Analysis

- Average price: £35.07
- Minimum price: £10.00
- Maximum price: £59.99

### 2. Top Expensive Books

The most expensive book in the dataset is *The Perfect Play*, priced at £59.99.

### 3. Rating Analysis

- 1-star ratings: 22.6%
- 2-star ratings: 19.6%
- 3-star ratings: 20.3%
- 4-star ratings: 17.9%
- 5-star ratings: 19.6%

### 4. Category Analysis

The highest book counts were observed in:

- Default: 152
- Nonfiction: 110
- Sequential Art: 75
- Add a comment: 67
- Fiction: 65

Some category labels require further data-quality investigation.

### 5. Stock Availability

All 1,000 scraped books were marked as in stock.

### 6. Correlation Analysis

The correlation between book price and customer rating is 0.028, indicating a very weak positive linear relationship.

## Visualizations

The project includes the following visualizations:

1. Book Price Distribution
2. Rating Distribution
3. Top 10 Book Categories
4. Price vs Rating
### Book Price Distribution
![Price Distribution](charts/price_distribution.png)

### Rating Distribution
![Rating Distribution](charts/rating_distribution.png)

### Category Distribution
![Category Distribution](charts/category_distribution.png)

### Price vs Rating
![Price vs Rating](charts/price_vs_rating.png)

## Key Business Insights

- The average book price is £35.07.
- Higher book prices do not necessarily indicate better customer ratings.
- The rating distribution is relatively balanced across five rating levels.
- Nonfiction is the second-largest category in the collected data.
- All scraped books were marked as available.
- Book price has almost no linear correlation with customer rating.

## Project Structure

```text
CodeAlpha_WebScraping/
│
├── scraper.py
├── books_dataset.csv
├── Books_Data_Analysis.ipynb
├── README.md
│
└── charts/
    ├── price_distribution.png
    ├── rating_distribution.png
    ├── category_distribution.png
    └── price_vs_rating.png
```

## How to Run the Project

### 1. Install Required Libraries

```bash
py -m pip install requests beautifulsoup4 pandas matplotlib seaborn
```

### 2. Run the Web Scraper

```bash
py scraper.py
```

### 3. Open Jupyter Notebook

```bash
py -m notebook
```

Open `Books_Data_Analysis.ipynb` to explore the analysis.

## Conclusion

This project demonstrates the practical application of web scraping and exploratory data analysis using Python. It converts raw website information into a structured dataset and meaningful insights through statistical analysis and visualization.

---

**Project Type:** Data Analytics | Web Scraping | Exploratory Data Analysis

**Tools:** Python, BeautifulSoup, Requests, Pandas, Matplotlib, Seaborn
