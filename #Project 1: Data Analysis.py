#Project 1: Data Analysis
#Name: Asiah Bays
#Student ID: 8241 2056
#Email: abays@umich.edu
#Collaborators: N/A
#AI Used: Chatgpt code correction, test cases (used a lot), formatting and terminal help
#Dataset: SampleSuperstore.csv

#import the csv file
import csv

#function for opening csv file and reading 
def read_csv(filename):
    with open(filename, newline='') as f:
        reader = csv.DictReader(f) #turns each row into a dictionary
        data = list(reader)
    return data

#func 2: print columns, rows, and number of rows
def data_info(data):
    print("Columns in set:", data[0].keys()) #print keys of first row (column names)
    print("\nSample row:", data[0]) #print first row of data
    print("\nNumber of rows:", len(data)) #print number of rows
    return

#func 3: total sales by region and category 
def total_sales_by_region_and_category(data): 
    #make empty dictionary to hold sales summary
    sales_summary = {} 
    for row in data: #iterate through each row in data
        category = row['Category'] #retrieve category and region from row
        region = row['Region'] 
        sales = float(row['Sales'])#convert sales (string) to float

        #if  category not in sales summary add it
        # and if region not in category add it
        if category not in sales_summary:
            sales_summary[category] = {} #initialize empty dictionary for category
        
        if region not in sales_summary[category]: 
            sales_summary[category][region] = 0 #initialize sales to 0 for region in category
        sales_summary[category][region] += sales #add sales to the correct category and region
    return sales_summary


#func 4: region with highest sales for each category
def highest_sales_region_by_category(sales_summary):
    top_regions = {}
    for category, regions in sales_summary.items(): #iterate through each cat. and ist region
        top_region = max(regions, key=regions.get) #get region with highest sales with max
        top_regions[category] = (top_region, regions[top_region]) #store region and sales amount in a tuple
    return top_regions

#func 5: write reults to text file
def write_results(top_regions, filename='results.txt'): #defaults filename as results.txt
    with open(filename, 'w') as f:
        for category, (region, sales) in top_regions.items(): #iterate through each category and its top region and sales
            f.write(f"Category: {category}, Top Region: {region}, Sales: ${sales:.2f}\n") #.2f is 2 decimal places
    print(f"Results written to {filename}") 
    return

#main function to run all the functions
def main():
    data = read_csv('SampleSuperstore.csv') #read csv file
    data_info(data) #print info about data
    sales_summary = total_sales_by_region_and_category(data) #get sales summary
    top_regions = highest_sales_region_by_category(sales_summary) #get top regions by category
    write_results(top_regions) #write results to text file

if __name__ == "__main__": #run main function
    main() #main function calls all other functions

    #TEST CASES!

    #reading csv file test
data = read_csv('SampleSuperstore.csv') #read csv file
assert len(data) > 0, "CSV data should not be empty" #check data is not empty

#total sales by region and category test
sales_summary = total_sales_by_region_and_category(data) #get sales summary
assert 'Furniture' in sales_summary, "Furniture category should be in sales summary" #check Furniture category exists
assert 'East' in sales_summary['Furniture'], "East region should be in Furniture category" #check East region exists in Furniture category

     #check sales value is float and non-negative
sales_float_str = [{'Category':'Office Supplies','Region':'East','Sales':'123.45'}] #sample data
summary = total_sales_by_region_and_category(sales_float_str) 
assert summary['Office Supplies']['East'] == 123.45 #check sales value is correct and is a float

#test highest sales region by category
top_regions = highest_sales_region_by_category(sales_summary) #
for category, (region, total) in top_regions.items(): #iterate through each category and its top region and sales
    assert region in sales_summary[category], f"Top region for {category} not in sales summary" #check region exists in sales summary

#edge case for empty sales summary
    empty_summary = {}
top = highest_sales_region_by_category(empty_summary)
assert top == {}, "Empty input should return empty dict" #check empty input returns empty dict

#test write results function
write_results(top_regions, 'test_results.txt')
with open('test_results.txt', 'r') as f: 
    lines = f.readlines()
    assert len(lines) == len(top_regions), "Number of lines in results file should match number of categories" #check number of lines in file matches number of categories

#edge case for large sales values (genai helped )
    large_sales = {'Furniture': ('West', 1e9)} #1 billion
write_results(large_sales, 'large_sales.txt') #write to file
with open('large_sales.txt') as f: 
    contents = f.read()
assert '1000000000.00' in contents 





    