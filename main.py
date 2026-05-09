from cleaning import load_data, column_drop, clean_rate, clean_approx_cost, clean_rest_type, clean_location, clean_cuisines
from visualization import top_locations_bar, rating_distribution_histogram, online_order_vs_rate_bar, cost_vs_rating_scatter, type_vs_cost_barh
def main():
    df = load_data()
    df = column_drop(df)
    df = clean_rate(df)
    df = clean_approx_cost(df)  
    df = clean_rest_type(df)
    df = clean_location(df) 
    df = clean_cuisines(df)
    df.to_csv("data/cleaned_zomato.csv", index=False)

    top_locations_bar(df)
    rating_distribution_histogram(df)
    online_order_vs_rate_bar(df)
    cost_vs_rating_scatter(df)
    type_vs_cost_barh(df)


if __name__ == "__main__":
    main()