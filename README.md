
# Ship Data Analysis CLI

A command-line interface application for analyzing and visualizing maritime ship data. This tool provides comprehensive analysis capabilities including geographical distribution, speed statistics, country-based analysis, and ship type categorization.

## Features

- **Country Analysis**: List and rank countries by ship count
- **Ship Type Distribution**: Analyze ships by their type categories
- **Ship Search**: Find ships by name with partial matching
- **Geographic Visualization**: Generate scatter plot maps of ship locations
- **Speed Analysis**: Create histograms of ship speed distributions
- **Interactive CLI**: User-friendly command-line interface with help system

## Prerequisites

### Required Dependencies

```bash
pip install matplotlib
```

### Required Files

- `load_data.py` - Data loading module that provides ship data
- Ship data source (format depends on your `load_data` implementation)

## Installation

1. Clone or download the repository
2. Ensure `load_data.py` is in the same directory
3. Install required dependencies:

```bash
pip install matplotlib
```

4. Run the application:

```bash
python ship_analysis.py
```

## Usage

### Starting the Application

```bash
python ship_analysis.py
```

You'll be greeted with:
Welcome to the Ships CLI! Enter 'help' to view available commands.

### Available Commands

#### `help`
Displays all available commands and their usage.

**Usage:**
```bash
help
```

**Example Output:**
Australia  
Brazil  
Canada  
Denmark  
...

#### `top_countries <N>`
Displays the top N countries with the most ships.

**Usage:**
top_countries 5

**Example Output:**
1 Panama - 1247  
2 Liberia - 892  
3 Marshall Islands - 654  
4 Singapore - 531  
5 Hong Kong - 423

#### `ship_type`
Shows the count of ships grouped by their type.

**Usage:**
```bash
ship_type
```

**Example Output:**
Cargo - 3421  
Tanker - 2145  
Passenger - 876  
Fishing - 654  
...

#### `search_ship`
Search for ships by name (case-insensitive, partial matching).

**Usage:**
```bash
search_ship
```

You'll be prompted to enter a ship name, then matching results are displayed.

**Example Session:**
search_ship  
Enter the name of the ship you want to search for: pacific  
PACIFIC GLORY  
PACIFIC STAR  
TRANS-PACIFIC VOYAGER

#### `speed_histogram`
Generates a histogram visualization of ship speeds and saves it as a PNG file.

**Usage:**
```bash
speed_histogram
```

**Output:**
- Creates `speed_histogram.png` in the current directory
- Displays speeds in knots with 20 bins
- Shows distribution of ship speeds across the dataset

#### `draw_map`
Creates a scatter plot map showing the geographical locations of all ships.

**Usage:**
```bash
draw_map
```

**Output:**
- Creates `ships_map.png` in the current directory
- Plots ships using their latitude and longitude coordinates
- Blue markers indicate ship positions

## Data Structure

The application expects ship data with the following fields:
{  
'COUNTRY': str, # Country of registration  
'TYPE_SUMMARY': str, # Ship type category  
'SHIPNAME': str, # Name of the ship  
'LAT': float, # Latitude coordinate  
'LON': float, # Longitude coordinate  
'SPEED': float # Speed in knots  
}

## Technical Details

### Architecture

The application uses a **dispatcher pattern** for command routing:
- User commands are parsed and routed to appropriate handler functions
- Each command has a dedicated dispatcher function
- Main loop continues until program termination

### Data Processing

- **Counting Operations**: Uses dictionary-based counting for aggregation
- **Filtering**: Handles missing or invalid data gracefully with `dict.get()` and try/except blocks
- **Case-Insensitive Search**: Converts strings to lowercase for matching
- **Data Validation**: Filters out invalid coordinates and negative speeds

### Visualization

Both visualization functions use **matplotlib**:
- **Ship Map**: 12×6 figure with scatter plot, saved at default DPI
- **Speed Histogram**: 10×6 figure with 20 bins, skyblue bars with black edges

## Output Files

The application generates two types of output files:

### `ships_map.png`
- **Size**: 12×6 inches
- **Content**: Scatter plot of ship locations
- **X-axis**: Longitude
- **Y-axis**: Latitude
- **Markers**: Blue circles (size 10)

### `speed_histogram.png`
- **Size**: 10×6 inches
- **Content**: Speed distribution histogram
- **X-axis**: Speed (knots)
- **Y-axis**: Number of ships
- **Bins**: 20 intervals
- **Color**: Skyblue with black edges

## Error Handling

The application includes robust error handling:

- **Invalid Commands**: Notifies user of unknown commands
- **Missing Arguments**: Prompts for required parameters
- **Invalid Data Types**: Catches ValueError for non-numeric inputs
- **Missing Data**: Skips records with missing coordinates or speeds
- **Empty Results**: Informs user when no data matches criteria

## Example Session

Welcome to the Ships CLI! Enter 'help' to view available commands.

help  
Available command:  
help  
show_countries  
top_countries <num_countries>  
ship_type  
search_ship  
speed_histogram  
draw_map

top_countries 3  
1 Panama - 1247  
2 Liberia - 892  
3 Marshall Islands - 654

search_ship  
Enter the name of the ship you want to search for: queen  
QUEEN MARY 2  
QUEEN ELIZABETH  
QUEEN VICTORIA

draw_map  
Map saved as 'ships_map.png'

speed_histogram  
Histogram saved as 'speed_histogram.png'

text

## Limitations

- **No Exit Command**: Currently requires Ctrl+C to exit (consider adding 'exit' or 'quit' command)
- **No Data Persistence**: Generated files are overwritten on each command execution
- **No Export Options**: Cannot export analysis results to CSV or other formats
- **Fixed Parameters**: Histogram bins (20) and figure sizes are hardcoded

## Future Enhancements

### Potential Features
- Add exit/quit command for graceful termination
- Export functionality (CSV, JSON, Excel)
- More visualization options (heatmaps, time-series)
- Filter by date ranges or specific regions
- Statistical summaries (mean, median, standard deviation)
- Interactive map with zoom capabilities
- Ship trajectory tracking
- Real-time data updates
- Multiple ship type comparisons
- Country flag visualization on maps

### Code Improvements
- Use `collections.Counter` for more efficient counting
- Add data validation on load
- Implement caching for repeated queries
- Add unit tests
- Configuration file for customization
- Logging system for debugging
- Pagination for large result sets

## Performance Considerations

- **Data Loading**: All data loaded into memory at startup
- **Search Complexity**: O(n) linear search for ship names
- **Visualization**: May be slow with very large datasets (>100,000 ships)
- **Memory Usage**: Proportional to dataset size

## Troubleshooting

### "No valid locations found"
- Check that your data includes LAT and LON fields
- Verify coordinates are numeric values
- Ensure data is properly loaded

### "No valid data found" (histogram)
- Verify SPEED field exists in dataset
- Check that speed values are numeric
- Ensure at least one ship has speed ≥ 0

### "Unknow command" error
- Check spelling of command
- Type `help` to see available commands
- Ensure no extra spaces in command

## License

This project is licensed under the MIT License.

## Contributing

Contributions are welcome! Areas for improvement:
- Additional analysis features
- Performance optimizations
- Better error handling
- Enhanced visualizations
- Documentation improvements
- Test coverage

## Support

For issues or questions:
- Check the troubleshooting section
- Review the example session
- Verify data format compatibility
- Ensure all dependencies are installed

---

**Note**: This tool is designed for maritime data analysis and requires properly formatted ship data. Ensure your `load_data.py` module returns data in the expected format.

