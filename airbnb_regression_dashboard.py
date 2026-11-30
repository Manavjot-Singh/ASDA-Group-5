# /// script
# dependencies = [
#     "altair==6.3.0",
#     "marimo>=0.26.0",
#     "numpy==2.5.5",
#     "openpyxl==3.1.5",
#     "pandas==3.1.1",
#     "pingouin==0.7.0",
# ]
# ///

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import pandas as pd
    import altair as alt
    import numpy as np
    import pingouin as pg

    return alt, mo, np, pd, pg


@app.cell
def _(mo):
    group = "Group 5"
    members = ["Manavjot Singh", "Gauri Chitnis", "Rosemary Marion Ndyemanya"]

    header = mo.vstack(
        [
            mo.md("# Airbnb prices and gentrification"),
            mo.md(f"## {group}"),
            mo.md(f"**Members:** {', '.join(members)}"),
        ],
        gap=1,
    ).style(
        border="1px solid #ddd",
        border_radius="8px",
        padding="16px",
    )

    header
    return


@app.cell
def _(pd):
    base_url = "https://docs.google.com/spreadsheets/d/"
    doc_id = "1ecopK6oyyb4d_7-QLrCr8YlgFrCetHU7-VQfnYej7JY/"
    format_doc = "export/format=excel"

    url = base_url + doc_id + format_doc

    excel_file = pd.ExcelFile(url)
    return (excel_file,)


@app.cell
def _(excel_file, pd):
    dfs = []

    for sheet in excel_file.sheet_names:
        _df = excel_file.parse(sheet)
        _df["city"] = sheet.split("_")[0]
        _df["type_of_day"] = sheet.split("_")[1]
        dfs.append(_df)

    df = pd.concat(dfs, ignore_index=True)
    return (df,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ###Selected weekend offers to not combine possible repeat offers across weekdays and weekends.
    """)
    return


@app.cell
def _(df, mo):
    # Selecting weekend offers so we don't combine possible repeat offers across weekdays and weekends.
    airbnb_weekends = df[df["type_of_day"] == "weekends"].copy()

    # Checking the sample size, missing values and prices to ensure the data is suitable for analysis.
    mo.vstack([
        mo.md(f"**Number of Weekend offers: {len(airbnb_weekends):,}**"),
        # airbnb_weekends.isna().sum().rename("Missing values"),
        # mo.md(
        #     f"**Prices at or below zero:** "
        #     f"{(airbnb_weekends['realSum'] <= 0).sum()}"
        # )
    ])
    return (airbnb_weekends,)


@app.cell
def _(airbnb_weekends, np):
    # Creating a separate dataset for analysis
    airbnb_data = airbnb_weekends.copy()

    # Calculating the natural logarithm of price
    airbnb_data["log_price"] = np.log(airbnb_data["realSum"])

    # Comparing the original and transformed prices
    # airbnb_data[["realSum", "log_price"]].head()
    return (airbnb_data,)


@app.cell
def _(airbnb_data):
    # Choosing numerical predictors to check
    predictor_columns = [
        "person_capacity",
        "bedrooms",
        "dist",
        "metro_dist",
        "attr_index_norm",
        "rest_index_norm",
        "cleanliness_rating",
        "guest_satisfaction_overall"
    ]

    # Calculating correlations between predictors
    predictor_corr = airbnb_data[predictor_columns].corr()

    # Displaying rounded results
    # predictor_corr.round(2)
    return


@app.cell(hide_code=True)
def _(mo):
    _note = mo.md(r"""
    Cleanliness and overall guest satisfaction are strongly correlated (r = 0.71). We retain overall guest satisfaction to represent guest ratings and exclude cleanliness from the initial models to reduce overlap.
    """)
    return


@app.cell
def _():
    #Check room categories and city names before creating dummies
    # mo.vstack([
    #     airbnb_data["room_type"].value_counts(),
    #     airbnb_data["city"].value_counts()
    # ])
    return


@app.cell
def _(airbnb_data, pd):
    #Converting room types and cities into 0/1 columns
    airbnb_dummies = pd.get_dummies(
        airbnb_data[["room_type", "city"]],
        drop_first=True,
        dtype=int
    )

    # Checking the new column names
    # airbnb_dummies.head()
    return (airbnb_dummies,)


@app.cell(hide_code=True)
def _(mo):
    _note = mo.md(r"""
    Reference categories: Entire home/apt for room type and Amsterdam for city. A value of 1 indicates membership in the named category; 0 indicates otherwise. All zeros within a category group represent its reference category.
    """)
    return


@app.cell
def _(airbnb_data, airbnb_dummies, pd):
    # Selecting numerical predictors for the initial models
    model_numeric_columns = [
        "person_capacity",
        "bedrooms",
        "dist",
        "metro_dist",
        "attr_index_norm",
        "rest_index_norm",
        "guest_satisfaction_overall",
        "host_is_superhost",
        "multi",
        "biz"
    ]

    # Combining numerical predictors and category dummies
    model_X = pd.concat(
        [
            airbnb_data[model_numeric_columns].astype(float),
            airbnb_dummies
        ],
        axis=1
    )

    # Selecting the outcome to be explained
    model_y = airbnb_data["log_price"]

    # Checking the prepared predictor table
    # model_X.head()
    return model_X, model_y


@app.cell
def _():
     #Creating a dropdown with all cities
    # city_selector = mo.ui.dropdown(
    #     options=["All cities"] + sorted(airbnb_data["city"].unique().tolist()),
    #     value="All cities",
    #     label="Choose a city"
    # )
    # city_selector
    return


@app.cell
def _():
     # Filtering the data using the selected city
    # if city_selector.value == "All cities":
    #     city_data = airbnb_data.copy()
    # else:
    #     city_data = airbnb_data[
    #         airbnb_data["city"] == city_selector.value
    #     ].copy()

    # # Displaying the number of offers selected
    # mo.md(f"**Weekend offers selected: {len(city_data):,}**")
    return


@app.cell
def _():
     # Checking that predictors and outcome are ready
    # mo.md(f"""
    # **Data preparation checks**
    # - Offers: {len(model_X):,}
    # - Predictor columns: {model_X.shape[1]}
    # - Missing predictor values: {model_X.isna().sum().sum()}
    # - All predictor and outcome values finite: {np.isfinite(model_X.to_numpy()).all() and np.isfinite(model_y.to_numpy()).all()}
    # - Predictor and outcome row labels match: {model_X.index.equals(model_y.index)}
    # """)
    return


@app.cell
def _():
    # select basic numerical variables -- they describe basic characteristics of an airbnb listing and its location

    basic_columns = [
        "person_capacity",
        "bedrooms",
        "dist",
        "metro_dist",
        "attr_index_norm",
        "rest_index_norm",
        "guest_satisfaction_overall"
    ]
    return (basic_columns,)


@app.cell
def _(basic_columns, model_X, model_y, pg):
    # select predictors for model 1

    X_model1 = model_X[basic_columns]

    # fit the regression

    model_1 = pg.linear_regression(X_model1, model_y)

    # model_1
    return (model_1,)


@app.cell
def _(model_1, np):
    # calculate percentage effects
    model_1["effect_percent"] = (
        np.exp(model_1["coef"]) - 1
    ) * 100

    # select important columns
    model_1_results = model_1[
        ["names", "coef", "effect_percent", "pval"]
    ]

    # model_1_results.round(3)
    return (model_1_results,)


@app.cell
def _(alt, model_1_results):
    _m1 = model_1_results[model_1_results["names"] != "Intercept"]
    model_1_chart = (
        alt.Chart(_m1).mark_bar().encode(
            y=alt.Y("names:N", title=None, sort="-x"),
            x=alt.X("effect_percent:Q", title="Change in price (%) per one-unit increase"),
            color=alt.condition(
                alt.datum.effect_percent > 0,
                alt.value("#4c78a8"),  
                alt.value("#e45756")    
        ),
        tooltip=[
            alt.Tooltip("names:N", title="Predictor"),
            alt.Tooltip("effect_percent:Q", title="Change (%)", format=".2f"),
            alt.Tooltip("pval:Q", title="p-value", format=".3f")
        ]).properties(title="Model 1: price effect of each predictor", width=450, height=300))
    # model_1_chart
    return (model_1_chart,)


@app.cell
def _(model_X):
    # model 2

    room_columns = [
        col for col in model_X.columns
        if col.startswith("room_type_")]

    city_columns = [
        col for col in model_X.columns
        if col.startswith("city_")]
    return city_columns, room_columns


@app.cell
def _(basic_columns, city_columns, model_X, room_columns):
    X_model2 = model_X[basic_columns + room_columns + city_columns]
    return (X_model2,)


@app.cell
def _(X_model2, model_y, pg):
    model_2 = pg.linear_regression(X_model2, model_y)

    # model_2
    return (model_2,)


@app.cell
def _(model_2, np):
    # calculate percentage effects
    model_2["effect_percent"] = (
        np.exp(model_2["coef"]) - 1
    ) * 100

    # select important columns
    model_2_results = model_2[
        ["names", "coef", "effect_percent", "pval"]
    ]

    # model_2_results.round(3)
    return (model_2_results,)


@app.cell
def _(alt, model_2_results, np):
    _m2 = model_2_results[model_2_results["names"] != "Intercept"].copy()
    _m2["group"] = np.where(
        _m2["names"].str.startswith("room_type_"), "Room type (vs. entire home)",
        np.where(
            _m2["names"].str.startswith("city_"), "City (baseline Amsterdam)",
            "Listing and location"
        )
    )

    model_2_chart = (alt.Chart(_m2).mark_bar().encode(
            y=alt.Y("names:N", title=None, sort="-x"),
            x=alt.X("effect_percent:Q", title="Change in price (%)"),
            color=alt.Color("group:N", title=None),
            tooltip=[
                alt.Tooltip("names:N", title="Predictor"),
                alt.Tooltip("effect_percent:Q", title="Change (%)", format=".2f"),
                alt.Tooltip("pval:Q", title="p-value", format=".3f")
        ]).properties(title="Model 2: price effect of each predictor", width=450, height=450)
    )
    # model_2_chart
    return (model_2_chart,)


@app.cell
def _():
    # model 3

    host_columns = [
        "host_is_superhost",
        "multi",
        "biz"
    ]
    return (host_columns,)


@app.cell
def _(basic_columns, city_columns, host_columns, model_X, room_columns):
    X_model3 = model_X[basic_columns + room_columns + city_columns + host_columns]
    return (X_model3,)


@app.cell
def _(X_model3, model_y, pg):
    model_3 = pg.linear_regression(X_model3, model_y)

    # model_3
    return (model_3,)


@app.cell
def _(model_3, np):
    # calculate percentage effects
    model_3["effect_percent"] = (
        np.exp(model_3["coef"]) - 1
    ) * 100

    # select important columns
    model_3_results = model_3[
        ["names", "coef", "effect_percent", "pval"]
    ]

    # model_3_results.round(3)
    return (model_3_results,)


@app.cell
def _(alt, model_3_results, np):
    _m3 = model_3_results[model_3_results["names"] != "Intercept"].copy()
    _m3["group"] = np.where(
        _m3["names"].str.startswith("room_type_"), "Room type (vs. entire home)",
        np.where(
            _m3["names"].str.startswith("city_"), "City (vs. Amsterdam)",
            np.where(
                _m3["names"].isin(["host_is_superhost", "multi", "biz"]),
                "Host (vs. single-listing, non-superhost)",
                "Listing and location"
            )
        )
    )
    model_3_chart = (alt.Chart(_m3).mark_bar().encode(
            y=alt.Y("names:N", title=None, sort="-x"),
            x=alt.X("effect_percent:Q", title="Change in price (%)"),
            color=alt.Color("group:N", title=None),
            tooltip=[
                alt.Tooltip("names:N", title="Predictor"),
                alt.Tooltip("effect_percent:Q", title="Change (%)", format=".2f"),
                alt.Tooltip("pval:Q", title="p-value", format=".3f")
            ]).properties(title="Model 3: price effect of each predictor", width=450, height=500))

    return (model_3_chart,)


@app.cell
def _(model_1, model_2, model_3, pd):
    model_comparison = pd.DataFrame({
        "Model": ["Model 1", "Model 2", "Model 3"],
        "R2": [
            model_1["r2"].iloc[0],
            model_2["r2"].iloc[0],
            model_3["r2"].iloc[0]
        ],
        "Adjusted R2": [
            model_1["adj_r2"].iloc[0],
            model_2["adj_r2"].iloc[0],
            model_3["adj_r2"].iloc[0]
        ]
    })

    # model_comparison.round(7)
    return (model_comparison,)


@app.cell(hide_code=True)
def _():
    # mo.md(r"""
    # Model 1 accounts for about 37.5% of the variation in Airbnb prices. Adding city and room-type variables in Model 2 substantially increases explanatory power to 65%. Model 3, which also includes host characteristics, explains about 65.7% of the variation. This suggests that city and room type are important factors in explaining Airbnb prices, while host characteristics add only a modest improvement.
    # """)
    return


@app.cell
def _(model_1_results, model_2_results, model_3_results, pd):
    # select important predictors
    important_predictors = [
        "dist",
        "room_type_Private room",
        "room_type_Shared room",
        "host_is_superhost",
        "multi",
        "biz"
    ]

    # create a function to get percentage effects
    def get_effects(model_results):
        return model_results.set_index("names")["effect_percent"]

    # combine the three models
    coefficient_comparison = pd.DataFrame({
        "Model 1": get_effects(model_1_results),
        "Model 2": get_effects(model_2_results),
        "Model 3": get_effects(model_3_results)
    })

    # keep only the selected predictors
    coefficient_comparison = coefficient_comparison.loc[
        important_predictors
    ]

    # coefficient_comparison.round(2)
    return


@app.cell(hide_code=True)
def _():
    # mo.md(r"""
    # Key findings (Model 3)

    # Location: Each additional unit of distance from the city centre is associated with approximately 1.56% lower prices.

    # Room type: Private rooms are approximately 34.59% cheaper and shared rooms 56.79% cheaper than entire homes.

    # Superhosts: Their listings are associated with approximately 2.52% higher prices.

    # Host listing count: Hosts with 2–4 listings have approximately 5.37% higher prices, while hosts with more than 4 listings have approximately 13.91% higher prices than single-listing hosts.

    # All these associations are statistically significant (p < 0.001).
    # """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <!-- The regression analysis indicates that Airbnb prices are associated with property characteristics, location, room type and host characteristics. The inclusion of city and room-type controls substantially improves model performance, increasing R² from 37.5% to 65.0%. The distance coefficient changes from positive in Model 1 (+4.07%) to negative in Models 2 and 3 (approximately -1.6%), suggesting that controlling for city differences is important when examining the central-location price premium. Private and shared rooms are approximately 34.6% and 56.8% cheaper than entire homes, respectively. Furthermore, listings managed by hosts with more than four listings are associated with approximately 13.9% higher prices than those managed by single-listing hosts. Adding host characteristics increases R² only slightly, from 65.0% to 65.7%. Overall, the findings are consistent with several patterns relevant to the Airbnb and gentrification debate, although they do not establish a causal relationship or demonstrate residential displacement. -->
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <!-- Relevance to gentrification:

    The results are consistent with three patterns relevant to the gentrification debate:

    - A central-location price premium.
    - Higher prices for entire-home listings.
    - Higher prices among hosts managing multiple listings. -->
    """)
    return


@app.cell
def _(X_model3, model_y, pd, pg):
    _fit = pg.linear_regression(X_model3, model_y, as_dataframe=False)

    residual_df = pd.DataFrame({
        "predicted": _fit["pred"],
        "residual": _fit["residuals"]
    })

    # residual_df.describe().round(3)
    return (residual_df,)


@app.cell
def _(alt, np, pd, residual_df):
    ## written partially by AI
    _counts, _edges = np.histogram(residual_df["residual"], bins=50)
    _hist_df = pd.DataFrame({
        "start": _edges[:-1],
        "end": _edges[1:],
        "count": _counts,
        "zero": 0
    })

    residual_histogram = (
        alt.Chart(_hist_df)
        .mark_bar()
        .encode(
            x=alt.X("start:Q", title="Residual (log price)"),
            x2="end:Q",
            y=alt.Y("count:Q", title="Number of listings"),
            y2="zero:Q"
        )
        .properties(title="Residuals of Model 3", width=400, height=300)
    )

    # residual_histogram
    return (residual_histogram,)


@app.cell
def _(alt, pd, residual_df):
    # Randomly sample 5,000 points 
    _sample2 = residual_df.sample(5000, random_state=42)

    _points = (
        alt.Chart(_sample2).mark_circle(opacity=0.3, size=15).encode(
            x = alt.X("predicted:Q", title="Predicted log price", scale=alt.Scale(zero=False)),
            y = alt.Y("residual:Q", title="Residual")
        ))

    _zero_line = (
        alt.Chart(pd.DataFrame({"y": [0]})).mark_rule(color="red").encode(
            y = "y:Q"))

    residual_plot = (_points + _zero_line).properties(
        title="Residuals vs. predicted (Model 3)", width=400, height=300
    )

    # residual_plot
    return (residual_plot,)


@app.cell
def _(
    mo,
    model_1,
    model_1_chart,
    model_1_results,
    model_2,
    model_2_chart,
    model_2_results,
    model_3,
    model_3_chart,
    model_3_results,
    model_comparison,
    residual_histogram,
    residual_plot,
):
    _cols = {
        "names": "Predictor",
        "coef": "Coefficient",
        "effect_percent": "Effect (%)",
        "pval": "p-value"
    }

    _e1 = model_1_results.set_index("names")["effect_percent"]
    _e2 = model_2_results.set_index("names")["effect_percent"]
    _e3 = model_3_results.set_index("names")["effect_percent"]

    _tab1 = mo.vstack([
        model_1_chart,
        mo.accordion({
            "Full coefficient table": mo.ui.table(
                model_1_results.rename(columns=_cols).round(3),
                selection=None, page_size=10
            )
        }),
        mo.md(f"""**Fit:** R² = {model_1['r2'].iloc[0]:.1%}, adjusted R² = {model_1['adj_r2'].iloc[0]:.1%}

    Basic listing and location characteristics only with all cities combined.

    Distance to the centre shows a positive effect ({_e1['dist']:+.1f}% per km). This is misleading as it mixes up differences between cities.""")
    ])

    _tab2 = mo.vstack([
        model_2_chart,
        mo.accordion({
            "Full coefficient table": mo.ui.table(
                model_2_results.rename(columns=_cols).round(3),
                selection=None, page_size=10
            )
        }),
        mo.md(f"""**Fit:** R² = {model_2['r2'].iloc[0]:.1%}, adjusted R² = {model_2['adj_r2'].iloc[0]:.1%}

    Adds room type and city and results in a big jump in explanatory power.

    - Private rooms are about {abs(_e2['room_type_Private room']):.0f}% cheaper and shared rooms about {abs(_e2['room_type_Shared room']):.0f}% cheaper than entire homes.
    - City bars are compared with Amsterdam.
    - With cities controlled distance now has a negative effect ({_e2['dist']:+.1f}% per km).""")
    ])

    _tab3 = mo.vstack([
        model_3_chart,
        mo.accordion({
            "Full coefficient table": mo.ui.table(
                model_3_results.rename(columns=_cols).round(3),
                selection=None, page_size=10
            )
        }),
        mo.md(f"""**Fit:** R² = {model_3['r2'].iloc[0]:.1%}, adjusted R² = {model_3['adj_r2'].iloc[0]:.1%}

    Adds host characteristics but there is only a small gain over Model 2.

    - Superhosts: {_e3['host_is_superhost']:+.1f}%
    - Hosts with 2–4 listings: {_e3['multi']:+.1f}%
    - Hosts with more than 4 listings: {_e3['biz']:+.1f}%

    All compared with single listing hosts (superhost compared with non-superhosts).""")
    ])

    _tab4 = mo.vstack([
        mo.ui.table(model_comparison.round(4), selection=None),
        mo.md("""
    Model 1 accounts for about 37.5% of the variation in Airbnb prices. Adding city and room-type variables in Model 2 substantially increases explanatory power to 65%. Model 3, which also includes host characteristics, explains about 65.7% of the variation. This suggests that city and room type are important factors in explaining Airbnb prices, while host characteristics add only a modest improvement.
    """),
        mo.accordion({
            "Summary of the regression analysis": mo.md("""
    The regression analysis indicates that Airbnb prices are associated with property characteristics, location, room type and host characteristics. The inclusion of city and room-type controls substantially improves model performance, increasing R² from 37.5% to 65.0%. The distance coefficient changes from positive in Model 1 (+4.07%) to negative in Models 2 and 3 (approximately -1.6%), suggesting that controlling for city differences is important when examining the central-location price premium. Private and shared rooms are approximately 34.6% and 56.8% cheaper than entire homes, respectively. Furthermore, listings managed by hosts with more than four listings are associated with approximately 13.9% higher prices than those managed by single-listing hosts. Adding host characteristics increases R² only slightly, from 65.0% to 65.7%. Overall, the findings are consistent with several patterns relevant to the Airbnb and gentrification debate, although they do not establish a causal relationship or demonstrate residential displacement.
    """)
        })
    ])

    _tab5 = mo.vstack([
        mo.hstack([residual_histogram, residual_plot], justify="start", gap=1),
    mo.md("""
    These checks use Model 3. **Left:** how the errors are distributed. **Right:** errors against predicted price, for a random sample of 5,000 listings (the red line is a perfect prediction).

    Most errors are small and cluster around 0, and the spread is similar across predicted prices. The right tail is longer which means a small number of listings are priced much higher than the model predicts but the residual plots do not show how much the model misses to explain.
    """)
    ])

    model_tabs = mo.ui.tabs({
        "Model 1": _tab1,
        "Model 2": _tab2,
        "Model 3": _tab3,
        "Model comparison": _tab4,
        "Residual checks": _tab5
    })

    model_tabs
    return


@app.cell(hide_code=True)
def _(mo):
    mo.vstack([
        mo.md("""
    ## Verdict

    **What drives Airbnb prices?** City and room type matter most. The final model explains about 65.7% of the variation in price.
    """),
        mo.accordion({
        "**What the data supports**": mo.md("""
    - Central location: each extra km from the city centre goes with about 1.6% lower prices, other things equal.
    - Room type: private rooms are about 35% cheaper and shared rooms about 57% cheaper than entire homes.
    - Professional hosts:** hosts with 2–4 listings charge about 5% more, and hosts with more than 4 listings about 14% more, than hosts with a single listing.
    - Superhosts: a small premium of about 2.5%.
    """),
        "**What the data does not support**": mo.md("""
    - Whether entire homes in the centre carry a special premium. We did not test this combination.
    - Any claim that Airbnb causes gentrification.
    """),
        "**What the data cannot tell**": mo.md("""
    - Not rents: the price is a two-night tourist stay, not what residents pay.
    - One snapshot: there is no time dimension, so it cannot show rising rents.
    - No residents: there is no information on residents, so it cannot show displacement.
    - Model fit: Residuals are mostly small, with no clear pattern across predicted prices. A small number of listings are priced much higher than the model predicts, so individual predictions can be far off.
    """),
        "**Relevance to gentrification**": mo.md("""
    The results are consistent with three patterns relevant to the gentrification debate:

    - A central-location price premium.
    - Higher prices for entire-home listings.
    - Higher prices among hosts managing multiple listings.
    """)
        }, multiple=True)
    ])
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
