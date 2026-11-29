
import csv

# data = csv.dumps(data.csv)
#     {
#         "name": "Finding Nemo",
#         "studio": "Pixar"
#     }
#     {
#         "name": "Saving Private Ryan",
#          "studio": "Amblin"
#     }


with open("data.csv") as csv_file:
    csv_reader = csv.reader(csv_file, delimiter=',', quotechar='"')
    for row in csv_reader:
        print(row[0])
