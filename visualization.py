from cleaning import get_top_locations, online_order_vs_rate
import matplotlib.pyplot as plt


def top_locations_bar(df):
    location_names, restaurant_count = get_top_locations(df)
    plt.barh(location_names, restaurant_count)
    plt.xlabel("Number of Restaurants")
    plt.title("Top 10 Locations with the Most Restaurants")
    plt.tight_layout()
    plt.savefig("images/top_locations.png")
    plt.show()

def rating_distribution_histogram(df):
    plt.hist(df["rate"], bins = 20, edgecolor='black')
    plt.xlabel("Rating")
    plt.ylabel("Number of Restaurants")
    plt.title("Distribution of Ratings")
    plt.tight_layout()
    plt.savefig("images/rating_distributions.png")
    plt.show()


def online_order_vs_rate_bar(df):
    mean_rate = online_order_vs_rate(df)
    labels = mean_rate.index
    sizes = mean_rate.values
    bars = plt.bar(labels, sizes, color=['blue', 'orange'])
    for bar in bars:
        height = bar.get_height()
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            height + 0.1,
            f"{height:.2f}",
            ha="center",
        )
    plt.ylim(0, 5)
    plt.xlabel("Online Order")
    plt.ylabel("Mean Rating")
    plt.title("Mean Rating by Online Order")
    plt.tight_layout()
    plt.savefig("images/online_order_vs_rate.png")
    plt.show()

def cost_vs_rating_scatter(df):
    cost = df["approx_cost(for two people)"] 
    rate = df["rate"]
    plt.scatter(cost , rate, alpha = 0.3)
    plt.xlabel("Approximate Cost for Two People")
    plt.ylabel("Rating")
    plt.title("Relationship between Approximate Cost and Rating")
    plt.tight_layout()
    plt.savefig("images/cost_vs_rating.png")
    plt.show()

def type_vs_cost_barh(df):
    type_mean_cost = df.groupby("listed_in(type)")["approx_cost(for two people)"].mean()
    labels = type_mean_cost.index
    sizes = type_mean_cost.values
    plt.barh(labels, sizes)
    plt.xlabel("Approximate Cost for Two People")
    plt.ylabel("Type of restaurant") 
    plt.title("Relationship between Type and Approximate Cost")
    plt.tight_layout()
    plt.savefig("images/type_vs_cost.png")
    plt.show()



                