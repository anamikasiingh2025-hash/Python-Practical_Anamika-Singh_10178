
# Q4.3 NumPy Numerical Weather/Sales Matrix Analyzer

import numpy as np

# 1. Create 1D NumPy Array of 120 Random Values
np.random.seed(42)

data = np.random.randint(100, 1000, 120).astype(float)

print("\n===== NUMPY WEATHER/SALES MATRIX ANALYZER =====")

print("\n1D Array of 120 Values:")
print(data)


# 2. Reshape into 30 Days and 4 Stores
matrix = data.reshape(30, 4)

print("\n30 Days x 4 Stores Matrix:")
print(matrix)


# 3. Reshape into 3 Weeks, 10 Days, 4 Stores
weekly_view = matrix.reshape(3, 10, 4)

print("\nWeekly View (3, 10, 4):")
print(weekly_view)


# 4. Row-wise Statistics
print("\n===== ROW-WISE STATISTICS =====")

row_sum = np.sum(matrix, axis=1)
row_mean = np.mean(matrix, axis=1)
row_std = np.std(matrix, axis=1)
row_argmax = np.argmax(matrix, axis=1)

print("Daily Sum:", row_sum)
print("Daily Mean:", row_mean)
print("Daily Standard Deviation:", row_std)
print("Maximum Store Index:", row_argmax)


# 5. Column-wise Statistics
print("\n===== COLUMN-WISE STATISTICS =====")

column_sum = np.sum(matrix, axis=0)
column_mean = np.mean(matrix, axis=0)
column_std = np.std(matrix, axis=0)
column_argmax = np.argmax(matrix, axis=0)

print("Store-wise Sum:", column_sum)
print("Store-wise Mean:", column_mean)
print("Store-wise Standard Deviation:", column_std)
print("Maximum Day Index:", column_argmax)


# 6. Array Indexing and Slicing
print("\n===== ARRAY SLICING =====")

print("First Week Data:")
print(weekly_view[0])

print("\nSecond Week, First Store:")
print(weekly_view[1, :, 0])

print("\nFirst 5 Days of Store 2:")
print(matrix[:5, 1])


# 7. Boolean Indexing and Outlier Detection
print("\n===== OUTLIER DETECTION =====")

percentile_90 = np.percentile(matrix, 90)

outliers = matrix[matrix > percentile_90]

print("90th Percentile:", percentile_90)
print("Outlier Values:", outliers)


# 8. Broadcasting - Percentage Share
print("\n===== BROADCASTING =====")

daily_total = np.sum(matrix, axis=1, keepdims=True)

percentage_share = (matrix / daily_total) * 100

print("Daily Percentage Share:")
print(np.round(percentage_share, 2))


# Apply 18% Tax
taxed_matrix = matrix * 1.18

print("\nValues After 18% Tax:")
print(np.round(taxed_matrix, 2))


# 9. Replace Invalid Values with Masked Medians
print("\n===== INVALID VALUE HANDLING =====")

clean_data = matrix.copy()

# Insert NaN values for demonstration
clean_data[0, 0] = np.nan
clean_data[5, 2] = np.nan
clean_data[10, 1] = np.nan

print("Data with Invalid Values:")
print(clean_data)


# Create Masked Array
masked_data = np.ma.masked_invalid(clean_data)

# Calculate Median for Each Store
store_medians = np.ma.median(masked_data, axis=0)

print("\nStore-wise Masked Medians:")
print(store_medians)


# Replace NaN values with Store-wise Median
for i in range(clean_data.shape[1]):

    mask = np.isnan(clean_data[:, i])

    clean_data[mask, i] = store_medians[i]


print("\nCleaned Data:")
print(clean_data)


# 10. Final Result
print("\n===== ANALYSIS COMPLETED SUCCESSFULLY =====")
