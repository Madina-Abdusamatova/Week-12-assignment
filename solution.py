def analyze_fines(filename):
    
    genre_totals = {}           
    severe_books = []          
    
    try:
        with open(filename, 'r') as file:
            for line in file:
                line = line.strip()           
                if line == "":                  
                    continue
                    
                parts = line.split(',')
                if len(parts) != 4:
                    continue                  

                title, genre, days_str, fine_str = parts
                
                try:
                    days = int(days_str)
                    fine_per_day = float(fine_str)
                    
                    total_fine = days * fine_per_day
                    
                    if genre in genre_totals:
                        genre_totals[genre] += total_fine
                    else:
                        genre_totals[genre] = total_fine
                       
                    if days > 30:
                        severe_books.append((title, days))
                        
                except ValueError:
                    continue
                    
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found!")
        return {}, []
        
    return genre_totals, severe_books


def save_fine_report(genre_totals, severe_books):

    with open("fine_report.txt", "w") as report:
        report.write("GENRE FINE REVENUE\n------------------\n")

        for genre in genre_totals:
            amount = genre_totals[genre]
            report.write(f"{genre}: ${amount:.2f}\n")
            
        report.write("\nSEVERE DELAYS (> 30 Days)\n-------------------------\n")

        if not severe_books:
            report.write("None found\n")
        else:
            for title, days in severe_books:             
                report.write(title + " (" + str(days) + " days)\n")


totals, severe = analyze_fines("overdue_log.txt")

if len(totals) > 0:
    save_fine_report(totals, severe)          
    print("Report saved to: fine_report.txt")
else:
    print("Nothing to report - check if file exists and has correct data")