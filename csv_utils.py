import csv

def read_csv(filepath):
    """"Read a CSV and return list of row dicts."""
    with open(filepath, newline="",  encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)
    
if __name__ == "__main__":

    scores = []
    # Test calls — run only when you execute the file directly                                                                                                                                  
    rows = read_csv("/tmp/test_data.csv")                                                                                                                                                       
    for row in rows:
        # Only print rows where score is above 90
        if float(row["score"]) > 90:
            print(row)
        # Add this row's score to the list — runs for EVERY row, not just the filtered ones 
        scores.append(float(row["score"] ))                                                                                                                                                     
                                                                                                                                                                                                    
    # After the loop finishes, calculate and print the average                                                                                                                                      
    average = sum(scores) / len(scores)                                                                                                                                                             
    print(average) 