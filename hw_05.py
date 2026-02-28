import os


# Custom pseudorandom number generator with a random initial seed
class PRNG:
    def __init__(self, seed=None):
        # Use a truly random seed if no seed is provided
        if seed is None:
            seed = int.from_bytes(os.urandom(4), 'big')  # Generate a random 32-bit integer
        self.state = seed

    def randint(self, low, high):
        # Simple linear congruential generator (LCG)
        self.state = (1103515245 * self.state + 12345) % (2 ** 31)
        return low + (self.state % (high - low + 1))


# Generate logistics dataset
def generate_logistics_dataset(num_warehouses=100, max_packages=1000, seed=None):
    """Generates a logistics dataset with a random or specified seed."""
    prng = PRNG(seed)  # Initialize PRNG with the seed or a random one
    data = []
    for i in range(1, num_warehouses + 1):
        warehouse_id = f"WH-{str(i).zfill(3)}"
        priority_level = prng.randint(1, 5)
        package_count = prng.randint(0, max_packages)
        data.append([warehouse_id, priority_level, package_count])
    return data


# Save dataset to a CSV file
def save_to_csv(data, file_name):
    """Saves the dataset to a CSV file."""
    with open(file_name, "w") as file:
        # Write the header
        file.write("Warehouse_ID,Priority_Level,Package_Count\n")
        # Write each row
        for row in data:
            file.write(",".join(map(str, row)) + "\n")


######### YOUR CODE GOES HERE ---  You shoud define here two_level_sorting and the 3 sorting functions
### Your three sorting functions should have global variable named as counter. So do not return it.
#Bubble Sort Implementation
def bubble_sort(dataset, mode):
    global counter
    length = len(dataset)

    if mode == "priority":  #Sorts the array according to prio levels
        for i in range(length - 1):
            swapped = False
            for j in range(length - 1 - i):
                counter += 1
                if dataset[j][1] > dataset[j + 1][1]:
                    dataset[j], dataset[j + 1] = dataset[j + 1], dataset[j]
                    swapped = True
                if dataset[j][1] == dataset[j + 1][1]:
                    swapped = True
            if not swapped: #This means sorted and breaks the loop
                break

    elif mode == "package": #Sorts the array according to package counts
        for pl_value in range(1, 6): # Iterate through groups
            group_indices = [i for i, row in enumerate(dataset) if row[1] == pl_value]
            if len(group_indices) <= 1:
                continue
            sub_data = [dataset[i] for i in group_indices]
            sub_length = len(sub_data)
            for i in range(sub_length - 1):
                swapped = False
                for j in range(sub_length - 1 - i):
                    counter += 1
                    if sub_data[j][2] > sub_data[j + 1][2]:
                        sub_data[j], sub_data[j + 1] = sub_data[j + 1], sub_data[j]
                        swapped = True
                    if sub_data[j][2] == sub_data[j + 1][2]:
                        swapped = True
            for local_i, global_i in enumerate(group_indices):
                dataset[global_i] = sub_data[local_i] # Update sorted group back to original array
    return dataset
# Merge Sort Implementation
def merge_sort(dataset, mode):
    global counter
    counter = 0

    def merge_sort_rec(data, start, end, mode):
        if end - start <= 0:
            return
        length = end - start + 1
        mid = (start + end) // 2 if length % 2 == 0 else start + (length // 2) - 1 # Find the middle index
        merge_sort_rec(data, start, mid, mode) # Sort left half
        merge_sort_rec(data, mid + 1, end, mode) # Sort right half
        merge(data, start, mid, end, mode) # Merge sorted halves

    def merge(data, start, mid, end, mode):
        left_index = start
        right_index = mid + 1
        merge_list = []
        while left_index <= mid and right_index <= end:
            left_item = data[left_index]
            right_item = data[right_index]

            if mode == "priority":
                if right_item[1] < left_item[1]:
                    global counter
                    counter += 1
                    merge_list.append(right_item)
                    right_index += 1
                else:
                    merge_list.append(left_item)
                    left_index += 1

            elif mode == "package":
                if left_item[1] != right_item[1]:
                    merge_list.append(left_item)
                    left_index += 1
                else:
                    if right_item[2] < left_item[2]:
                        counter += 1
                        merge_list.append(right_item)
                        right_index += 1
                    else:
                        merge_list.append(left_item)
                        left_index += 1
        while left_index <= mid:
            merge_list.append(data[left_index])
            left_index += 1
        while right_index <= end:
            merge_list.append(data[right_index])
            right_index += 1
        for i, item in enumerate(merge_list):
            data[start + i] = item

    if mode == "package":
        for pl_value in range(1, 6): # Iterate through groups
            group_indices = [i for i, row in enumerate(dataset) if row[1] == pl_value]
            if len(group_indices) <= 1:
                continue
            sub_data = [dataset[i] for i in group_indices]
            merge_sort_rec(sub_data, 0, len(sub_data) - 1, mode="package")
            for local_i, global_i in enumerate(group_indices):
                dataset[global_i] = sub_data[local_i] # Update sorted group back to original array
        return dataset
    if len(dataset) > 1:
        merge_sort_rec(dataset, 0, len(dataset) - 1, mode)
    return dataset
# Quick Sort Implementation
def quick_sort(dataset, mode):
    global counter
    counter = 0

    def quick_sort_rec(data, mode):
        global counter
        if len(data) <= 1:
            return data

        if len(data) == 2: # Special case: two elements
            pivot = data[1]
            counter += 1
            if mode == "priority":
                if data[0][1] <= pivot[1]:
                    return [data[0], pivot]
                else:
                    return [pivot, data[0]]

            elif mode == "package":
                if data[0][1] == pivot[1]:
                    if data[0][2] <= pivot[2]:
                        return [data[0], pivot]
                    else:
                        return [pivot, data[0]]
                else:
                    return data

        length = len(data)
        mid = length // 2
        pivot_index = mid if length % 2 == 1 else mid # Choose the middle element as the pivot
        pivot = data[pivot_index]
        counter += 1
        left = []
        pivot_list = []
        right = []

        for i, item in enumerate(data):
            if i == pivot_index:
                pivot_list.append(item) # Include pivot in the pivot list
                continue

            if mode == "priority":
                if pivot[1] > item[1]:
                    left.append(item)
                elif pivot[1] < item[1]:
                    right.append(item)
                else:
                    pivot_list.append(item)

            elif mode == "package":
                if item[1] == pivot[1]:
                    if pivot[2] > item[2]:
                        left.append(item)
                    elif pivot[2] < item[2]:
                        right.append(item)
                    else:
                        pivot_list.append(item)
                else:
                    pivot_list.append(item)

        # Recursively sort left and right partitions
        left_sorted = quick_sort_rec(left, mode)
        right_sorted = quick_sort_rec(right, mode)
        return left_sorted + pivot_list + right_sorted

    if mode == "package":
        for pl_value in range(1, 6): # Iterate through groups
            group_indices = [i for i, row in enumerate(dataset) if row[1] == pl_value]
            if len(group_indices) <= 1:
                continue
            subarray = [dataset[i] for i in group_indices]
            subarray_sorted = quick_sort_rec(subarray, mode="package")
            for local_i, global_i in enumerate(group_indices):
                dataset[global_i] = subarray_sorted[local_i]
        return dataset

    sorted_dataset = quick_sort_rec(dataset, mode)
    dataset[:] = sorted_dataset # Update the original array in-place
    return dataset
# Two-Level Sorting Function
def two_level_sorting(sorting_function, dataset):
    global counter
    counter = 0
    priority_sorted = sorting_function(dataset[:], mode="priority")
    priority_count = counter # Store the number of operations for 'priority' sort
    pc_dataset = priority_sorted[:]

    counter = 0
    package_sorted = sorting_function(pc_dataset, mode="package")
    package_count = counter # Store the number of operations for 'package' sort

    return package_sorted, priority_count, package_count
#########

def write_output_file(
        bubble_sorted, merge_sorted, quick_sorted,
        bubble_sort_pl_iterations, merge_sort_pl_counter, quick_sort_pl_counter,
        bubble_sort_pc_iterations, merge_sort_pc_counter, quick_sort_pc_counter,
        merge_check, quick_check
):
    """Write sorted results and comparisons to the output file."""
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as file:
        file.write("=== Bubble Sorted Results ===\n")
        # file.write(bubble_sorted.to_string() + "\n\n")
        file.write("Warehouse_ID  Priority_Level  Package_Count\n")
        file.write("-" * 40 + "\n")
        for row in bubble_sorted:
            file.write(f"{row[0]:<12}  {row[1]:<14}  {row[2]:<13}\n")
        file.write("\n")
        file.write("=== Comparison Results ===\n")
        if merge_check:
            file.write("Merge and Bubble sorts are identical.\n")
        else:
            file.write("Merge and Bubble sorts differ.\n")

        if quick_check:
            file.write("Quick and Bubble sorts are identical.\n")
        else:
            file.write("Quick and Bubble sorts differ.\n")

        file.write("\n=== Sort Performance Metrics ===\n")
        file.write(f"Bubble priority sort iteration count: {bubble_sort_pl_iterations}\n")
        file.write(f"Merge priority sort n_of right array is smaller than left: {merge_sort_pl_counter}\n")
        file.write(f"Quick priority sort recursive step count: {quick_sort_pl_counter}\n\n")

        file.write(f"Bubble package count sort iteration count: {bubble_sort_pc_iterations}\n")
        file.write(f"Merge package count n_of right array is smaller than left: {merge_sort_pc_counter}\n")
        file.write(f"Quick package count sort recursive step count: {quick_sort_pc_counter}\n")

    print(f"Results written to {OUTPUT_FILE}")


if __name__ == "__main__":
    # File paths and dataset size
    # Specify paths for input and output files
    INPUT_FILE = ".\hw05_input.csv"  # Path where the generated dataset will be saved
    OUTPUT_FILE = ".\hw05_output.txt"  # Path where the sorted results and metrics will be saved
    SIZE = 100  # Number of warehouses in the dataset

    # Generate the dataset
    dataset = generate_logistics_dataset(SIZE,max_packages=100)  # Generate a dataset with SIZE warehouses and max_packages packages

    # Save the generated dataset to the input file
    save_to_csv(dataset, INPUT_FILE)

    ###############################################################################################################
    # Perform sorting and counting operations
    # Sort using Bubble Sort and count iterations for Priority Level (_pl_) and Package Count (_pc_)
    bubble_sorted, bubble_sort_pl_iterations, bubble_sort_pc_iterations = two_level_sorting(bubble_sort, dataset)

    # Sort using Merge Sort and count recursive steps for Priority Level and Package Count
    merge_sorted, merge_sort_pl_counter, merge_sort_pc_counter = two_level_sorting(merge_sort, dataset)

    # Sort using Quick Sort and count recursive steps for Priority Level and Package Count
    quick_sorted, quick_sort_pl_counter, quick_sort_pc_counter = two_level_sorting(quick_sort, dataset)
    ###############################################################################################################

    # Comparisons
    # Check if Merge Sort results match Bubble Sort results
    merge_check = merge_sorted == bubble_sorted

    # Check if Quick Sort results match Bubble Sort results
    quick_check = quick_sorted == bubble_sorted

    # Write results and metrics to the output file
    write_output_file(
        bubble_sorted, merge_sorted, quick_sorted,
        bubble_sort_pl_iterations, merge_sort_pl_counter, quick_sort_pl_counter,
        bubble_sort_pc_iterations, merge_sort_pc_counter, quick_sort_pc_counter,
        merge_check, quick_check
    )



