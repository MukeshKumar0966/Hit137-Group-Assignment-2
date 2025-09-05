import os
import pandas as pd

def process_temperature_data():
    print("Processing temperature data...")
    folder_path = './temperatures'  # Folder where your CSV files are located
    all_files = [f for f in os.listdir(folder_path) if f.endswith('.csv')]

    all_data = []

    for file in all_files:
        try:
            # Extract the year from the filename
            year = int(file.split('_')[-1].split('.')[0])
            print(f"Processing file: {file}, Year: {year}")
        except ValueError:
            print(f"Skipping file {file}, invalid year format.")
            continue

        file_path = os.path.join(folder_path, file)
        df = pd.read_csv(file_path)

        # Print column names for debugging
        print(f"Columns in {file}: {df.columns}")

        # Reshape the data to have 'Month' and 'Temperature' columns
        df_long = pd.melt(df, id_vars=['STATION_NAME', 'STN_ID', 'LAT', 'LON'], 
                          var_name='Month', value_name='Temperature')

        # Convert 'Temperature' to numeric and drop NaN values
        df_long['Temperature'] = pd.to_numeric(df_long['Temperature'], errors='coerce')
        df_long.dropna(subset=['Temperature'], inplace=True)

        # Add the year column to the dataframe
        df_long['Year'] = year

        all_data.append(df_long)

    # Combine all dataframes into one
    df_all = pd.concat(all_data, ignore_index=True)
    print("Data processing complete.")
    return df_all

def calculate_seasonal_averages(df_all):
    print("Calculating seasonal averages...")

    # Define the months for each season
    seasons = {
        'Summer': ['December', 'January', 'February'],
        'Autumn': ['March', 'April', 'May'],
        'Winter': ['June', 'July', 'August'],
        'Spring': ['September', 'October', 'November']
    }

    seasonal_averages = {}

    # Iterate through each season
    for season, months in seasons.items():
        seasonal_data = df_all[df_all['Month'].isin(months)]
        seasonal_avg = seasonal_data['Temperature'].mean()
        seasonal_averages[season] = seasonal_avg

    # Output the seasonal averages to a file
    with open('average_temp.txt', 'w') as f:
        for season, avg_temp in seasonal_averages.items():
            f.write(f"{season}: {avg_temp:.1f}°C\n")
    print("Seasonal averages calculated and saved.")

def find_largest_temperature_range(df_all):
    print("Finding station(s) with largest temperature range...")

    # Calculate temperature range for each station
    station_ranges = {}
    for station in df_all['STATION_NAME'].unique():
        station_data = df_all[df_all['STATION_NAME'] == station]
        max_temp = station_data['Temperature'].max()
        min_temp = station_data['Temperature'].min()
        range_temp = max_temp - min_temp
        station_ranges[station] = {'Range': range_temp, 'Max': max_temp, 'Min': min_temp}

    # Find the station(s) with the largest range
    max_range = max(station_ranges.values(), key=lambda x: x['Range'])['Range']
    largest_range_stations = [station for station, data in station_ranges.items() if data['Range'] == max_range]

    # Output the results to a file
    with open('largest_temp_range_station.txt', 'w') as f:
        for station in largest_range_stations:
            data = station_ranges[station]
            f.write(f"Station {station}: Range {data['Range']:.1f}°C (Max: {data['Max']:.1f}°C, Min: {data['Min']:.1f}°C)\n")
    print("Temperature range analysis complete.")

def find_temperature_stability(df_all):
    print("Finding station(s) with most stable and most variable temperatures...")

    # Calculate standard deviation for each station
    station_stddevs = {}
    for station in df_all['STATION_NAME'].unique():
        station_data = df_all[df_all['STATION_NAME'] == station]
        stddev = station_data['Temperature'].std()
        station_stddevs[station] = stddev

    # Find the most stable (lowest stddev) and most variable (highest stddev) stations
    min_stddev = min(station_stddevs.values())
    max_stddev = max(station_stddevs.values())
    most_stable_stations = [station for station, stddev in station_stddevs.items() if stddev == min_stddev]
    most_variable_stations = [station for station, stddev in station_stddevs.items() if stddev == max_stddev]

    # Output the results to a file
    with open('temperature_stability_stations.txt', 'w') as f:
        for station in most_stable_stations:
            f.write(f"Most Stable: Station {station}: StdDev {min_stddev:.1f}°C\n")
        for station in most_variable_stations:
            f.write(f"Most Variable: Station {station}: StdDev {max_stddev:.1f}°C\n")
    print("Temperature stability analysis complete.")

def main():
    # Process temperature data from the folder
    df_all = process_temperature_data()

    # Calculate seasonal averages and write to file
    calculate_seasonal_averages(df_all)

    # Find station(s) with the largest temperature range and write to file
    find_largest_temperature_range(df_all)

    # Find station(s) with the most stable and most variable temperatures and write to file
    find_temperature_stability(df_all)

if __name__ == "__main__":
    main()
