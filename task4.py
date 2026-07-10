import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

matches = pd.read_csv(r"D:\CLLG STUFF\PYTHON INTERNSHIP\DATASCIENCE\matches.csv")
deliveries = pd.read_csv(r"D:\CLLG STUFF\PYTHON INTERNSHIP\DATASCIENCE\deliveries.csv")
top_runs = deliveries.groupby("batter")["batsman_runs"].sum().sort_values(ascending=False).head(10)

print("\nTop 10 Run Scorers")
print(top_runs)

plt.figure(figsize=(10,5))
sns.barplot(x=top_runs.values,y=top_runs.index,color='green')
plt.title("Top 10 IPL Run Scorers")
plt.xlabel("Runs")
plt.ylabel("Player")
plt.show()

player_stats = deliveries.groupby("batter").agg(
    Runs=("batsman_runs","sum"),
    Balls=("ball","count")
)
player_stats["Strike Rate"]=(player_stats["Runs"]/player_stats["Balls"])*100
strike_rate=player_stats[player_stats["Balls"]>=100]
top_sr=strike_rate.sort_values("Strike Rate",ascending=False).head(10)

print("\nTop Strike Rates")
print(top_sr)

plt.figure(figsize=(10,5))
sns.barplot(x=top_sr["Strike Rate"],y=top_sr.index,color='orange')
plt.title("Top Strike Rates")
plt.xlabel("Strike Rate")
plt.show()
team_matches=matches["team1"].value_counts()+matches["team2"].value_counts()
team_wins=matches["winner"].value_counts()
win_rate=(team_wins/team_matches*100).sort_values(ascending=False)

print("\nTeam Win Rate")
print(win_rate)

plt.figure(figsize=(10,6))
sns.barplot(x=win_rate.values,y=win_rate.index,color='yellow')
plt.title("IPL Team Win Rate")
plt.xlabel("Win Rate (%)")
plt.show()
season_runs=deliveries.merge(matches[["id","season"]],left_on="match_id",right_on="id")
season_summary=season_runs.groupby("season")["batsman_runs"].sum()

plt.figure(figsize=(10,5))
season_summary.plot(marker="o")
plt.title("Runs Scored Per Season")
plt.xlabel("Season")
plt.ylabel("Runs")
plt.grid(True)
plt.show()
dhoni = season_runs[season_runs["batter"] == "MS Dhoni"]
dhoni_runs = dhoni.groupby("season")["batsman_runs"].sum()

plt.figure(figsize=(10,5))
dhoni_runs.plot(marker="o", color="green", linewidth=2)
plt.title("MS Dhoni Runs Across Seasons")
plt.xlabel("Season")
plt.ylabel("Runs")
plt.grid(True)
plt.show()

print("\nMS Dhoni Season-wise Runs")
print(dhoni_runs)
summary=pd.DataFrame({
    "Top Run Scorers":top_runs
})

summary.to_csv("ipl_summary.csv")

print("\nSummary exported as 'ipl_summary.csv'")
print("\n"+"="*60)
print("INSIGHTS")
print("="*60)
print("1. Top run scorers consistently contributed across multiple seasons.")
print("2. Players with higher strike rates scored runs faster.")
print("3. Teams with higher win percentages maintained consistent performances.")
print("4. Total runs varied across IPL seasons.")
print("5. Player performance trends can be analyzed season-wise.")