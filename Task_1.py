import statistics
from rich.table import Table
from rich.console import Console

#Task-1
growth_list = [159, 162, 162, 159, 164, 157, 155,  161, 160, 159, 161, 155,
               170, 158, 157, 158, 163, 160, 161, 159]

growth_list_sum = sum(growth_list)
growth_list_quantity = len(growth_list)
growth_list_average = statistics.mean(growth_list)
growth_list_min = min(growth_list)
growth_list_max = max(growth_list)
growth_list_unic_quantity = len(list(set(growth_list)))
growth_list_median = statistics.median(growth_list)
growth_list_mode = statistics.mode(growth_list)
growth_list_dispersion = statistics.pvariance(growth_list)
growth_list_st_deviation = round(statistics.pstdev(growth_list), 2)

console = Console(color_system="truecolor", force_terminal=True)

table = Table(title="List Statistics", style="bold blue")

table.add_column("Metric", style="cyan", no_wrap=True)
table.add_column("Value", style="magenta")

table.add_row("Sum of elements", str(growth_list_sum))
table.add_row("Number of elements", str(growth_list_quantity))
table.add_row("Average value", str(growth_list_average))
table.add_row("Minimum", str(growth_list_min))
table.add_row("Maximum", str(growth_list_max))
table.add_row("Unique values quantity", str(growth_list_unic_quantity))
table.add_row("Median", str(growth_list_median))
table.add_row("Mode", str(growth_list_mode))
table.add_row("Variance", str(growth_list_dispersion))
table.add_row("Standard deviation", str(growth_list_st_deviation))

console.print(table)
