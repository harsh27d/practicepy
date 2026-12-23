numdata = df.select_dtypes(include=np.number)

mean = np.mean(numdata, axis=0)
median = np.median(numdata, axis=0)
std_values = np.std(numdata, axis=0)

statistics = pd.DataFrame({
    "mean": mean,
    "median": median,
    "Standard Values": std_values
})

print("Statistical Summary", statistics)