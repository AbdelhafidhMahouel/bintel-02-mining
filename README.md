# bintel-02-mining

[![Workflow Guide](https://img.shields.io/badge/Pro--Guide-pro--analytics--02-green)](https://denisecase.github.io/pro-analytics-02/workflow-b-apply-example-project/)
[![Python 3.14](https://img.shields.io/badge/python-3.14%2B-blue?logo=python)](./pyproject.toml)
[![MIT](https://img.shields.io/badge/license-see%20LICENSE-yellow.svg)](./LICENSE)

> Professional Python project: mining and exploring smart sales data.

## Project Description

This project focuses on reading raw business data into pandas DataFrames
for exploration and analysis.

We work with a realistic smart sales dataset containing
customers, products, and sales records.

We learn to:

- read raw CSV files into reusable pandas DataFrames
- inspect distributions of customers, products, and sales
- identify data quality issues that will need cleaning
- visualize price distributions and sales trends over time
- add reusable inspection and quality-check functions to the BI pipeline

## Working Files

You'll work with these areas:

- **data/raw** - raw smart sales CSV files (customers, products, sales)
- **docs/** - project narrative and documentation
- **src/bizintel/** - the app is an example; run only (no need to modify)
- **pyproject.toml** - update authorship & links
- **zensical.toml** - update authorship & links

## Instructions (pro-analytics-02)

Follow the
[step-by-step workflow guide](https://denisecase.github.io/pro-analytics-02/workflow-b-apply-example-project/)
to complete:

1. Phase 1. **Start & Run**
2. Phase 2. **Change Authorship**
3. Phase 3. **Read & Understand**
4. Phase 4. **Modify**
5. Phase 5. **Apply**

## Challenges

Challenges are expected.
Sometimes instructions may not quite match your operating system.
When issues occur, share screenshots, error messages, and details about what you tried.
Working through issues is part of implementing professional projects.

## Success

After completing Phase 1. **Start & Run**,
you'll have your own GitHub project,
and running the example module will print out:

```shell
========================
Executed successfully!
========================
```

A new file `project.log` will appear in the root project folder.

## Command Reference

<details>
<summary>Show command reference</summary>

### In a machine terminal (open in your `Repos` folder)

After you get a copy of this repo in your own GitHub account,
open a machine terminal in your `Repos` folder:

```shell
# Replace username with YOUR GitHub username.
git clone https://github.com/AbdelhafidhMahouel/bintel-02-mining

cd bintel-02-mining
code .
```

### In a VS Code terminal

These are listed for convenience.
For best results, follow the detailed instructions in
[pro-analytics-02 guide](https://denisecase.github.io/pro-analytics-02/).

```shell
uv self update
uv python pin 3.14
uv lock --upgrade
uv sync --extra dev --extra docs --upgrade

uvx pre-commit install
uvx pre-commit autoupdate

git add -A
uvx pre-commit run --all-files
# repeat if changes were made
uvx pre-commit run --all-files

# run the example module
uv run python -m bizintel.mining_case

# run common chores
uv run ruff format .
uv run ruff check . --fix
uv run python -m pyright
uv run python -m pytest
uv run python -m zensical build

# save progress
git add -A
git commit -m "update"
git push -u origin main
```

</details>


## Technical Modification

For this project, I created a custom Business Intelligence workflow by developing a new Python module named `mining_abdel.py` while keeping the original `mining_case.py` unchanged.

### Custom Enhancements

The following professional modifications were added:

- Calculated executive business KPIs including total revenue, average transaction, median transaction, highest and lowest transaction values, active customers, and products sold.
- Identified the best-performing and lowest-performing sales months.
- Calculated total revenue by customer region.
- Calculated total revenue by product category.
- Identified the top five products based on total revenue.
- Identified the top five customers based on total revenue.
- Enhanced the product price histogram by displaying the average product price with a reference line.
- Added four new business intelligence charts for executive reporting.
- Expanded the terminal output with detailed business insights and executive summaries.
- Improved logging to provide more meaningful information about the analysis results.

### Business Value

These modifications transform the original exploratory project into a more complete Business Intelligence reporting tool. Instead of only inspecting the datasets, the project now provides management-style analytics that help identify high-performing regions, product categories, products, customers, and monthly sales trends. These insights could support inventory planning, marketing strategies, customer relationship management, and executive decision-making.

### Custom Visualizations

The custom project generates six visualizations:

- Product Price Distribution with Average Price
- Monthly Sales Performance
- Total Revenue by Customer Region
- Total Revenue by Product Category
- Top 5 Products by Revenue
- Top 5 Customers by Revenue


## Notes

- Use the **UP ARROW** and **DOWN ARROW** in the terminal to scroll through past commands.
- Use `CTRL+f` to find (and replace) text within a file.
- You do not need to add to or modify `tests/`. They are provided for example only.
- Many files are silent helpers. Explore as you like, but nothing is required.
- You do NOT need to understand everything; understanding builds naturally over time.

## Troubleshooting >>>

If you see something like this in your terminal: `>>>` or `...`
You accidentally started Python interactive mode.
It happens.
Press `Ctrl+c` (both keys together) or `Ctrl+Z` then `Enter` on Windows.

## Example Output (Remove this Section after You Verify)

```shell
| INFO | ML | ========================
| INFO | ML | Executed successfully!
| INFO | ML | ========================
```

## Findings and Visuals

Take screenshots of your charts and provide them here with a discussion.
In Markdown, display a figure using:
an exclamation mark immediately followed by square brackets containing a useful caption
immediately followed by parentheses containing the relative path to your figure.

In your custom project:

- your figures and narrative should reflect your work
- this `README.md` should include your commands, process, and visuals
- `docs/index.md` should include your narrative

Replace these placeholders with screenshots from your own project run:

![Total Sales by Region](./docs/images/Figure_1.png)

![Total Sales by Product Category](./docs/images/Figure_2.png)

## Project Documentation

Additional project instructions, terms, and notes:

[docs/index.md](docs/index.md)

## Citation

[CITATION.cff](./CITATION.cff)

## License

[MIT](./LICENSE)
