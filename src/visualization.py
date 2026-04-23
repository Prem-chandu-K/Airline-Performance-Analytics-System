import matplotlib.pyplot as plt

def create_dashboard(df, route_delay, aircraft_load, route_revenue, delay_distribution):
    plt.figure(figsize=(18, 10))

    # 1. Route-wise Average Delay
    plt.subplot(2, 3, 1)
    route_delay.head(10).plot(kind='bar', color='red')
    plt.title("Top 10 Routes by Avg Delay")
    plt.xlabel("Route")
    plt.ylabel("Delay (Minutes)")
    plt.xticks(rotation=45)
    plt.grid(axis='y', linestyle='--', alpha=0.7)

    # 2. Load Factor by Aircraft
    plt.subplot(2, 3, 2)
    aircraft_load.plot(kind='bar', color='skyblue')
    plt.title("Load Factor by Aircraft Type")
    plt.xlabel("Aircraft Type")
    plt.ylabel("Load Factor")
    plt.xticks(rotation=45)
    plt.grid(axis='y', linestyle='--', alpha=0.7)

    # 3. Revenue by Route
    plt.subplot(2, 3, 3)
    route_revenue.head(10).plot(kind='bar', color='green')
    plt.title("Top 10 Revenue Routes")
    plt.xlabel("Route")
    plt.ylabel("Revenue")
    plt.xticks(rotation=45)
    plt.grid(axis='y', linestyle='--', alpha=0.7)

    # 4. Delay Category Distribution
    plt.subplot(2, 3, 4)
    delay_distribution.plot(kind='bar', color='orange')
    plt.title("Delay Category Distribution")
    plt.xlabel("Delay Category")
    plt.ylabel("Number of Flights")
    plt.xticks(rotation=0)
    plt.grid(axis='y', linestyle='--', alpha=0.7)

    # 5. Delay vs Load Factor
    plt.subplot(2, 3, 5)
    plt.scatter(df['delay_minutes'], df['load_factor'], alpha=0.6, color='purple')
    plt.title("Delay vs Load Factor")
    plt.xlabel("Delay (Minutes)")
    plt.ylabel("Load Factor")
    plt.grid(True, linestyle='--', alpha=0.7)

    # Empty subplot (for symmetry)
    plt.subplot(2, 3, 6)
    plt.axis('off')

    # Layout adjustment
    plt.tight_layout()

    plt.savefig("aeropulse_operations_dashboard.png", dpi=300)

    plt.show()