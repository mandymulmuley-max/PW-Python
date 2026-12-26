from playwright.sync_api import sync_playwright, expect, Page

def test_static_web_table(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    #locating table
    table=page.locator("table[name='BookTable'] tbody")
    expect(table).to_be_visible()

    #1. count total no of rows in table
    rows=table.locator("tr") #equals to table [name=book table]
    expect(rows).to_have_count(7)

    row_count=rows.count() #count total no of rows in table
    print("Number of rows in table:",row_count)


    #count total no of columns/header in table
    columns=rows.locator("th")
    expect(columns).to_have_count(4)

    column_count=columns.count()
    print("Number of columns in table:",column_count)

    # read all the data from the 2nd row of the table
    second_row_cells=rows.nth(2).locator('td') #returns from 2nd row of tabledata
    second_row_texts=second_row_cells.all_inner_texts()
    print("Second row data:",second_row_texts)
    expect(second_row_cells).to_have_text(['Learn Java', 'Mukesh', 'Java', '500'])
    print("Printing 2nd row data....")
    for text in second_row_texts:
        print(text)

    #read all the data from teh table (exclude header)
    all_row_data=rows.all()

    print("printing data from all the teh rows and columns..")
    for row in all_row_data[1:]:
        cols=row.locator('td').all_inner_texts()
        print(cols)

    # print book name where author name is mukesh- condtion based
    for row in all_row_data[1:]:
        author_name=row.locator('td').nth(1).inner_text()
        #print(author_name)
        if author_name=='Mukesh':
           Book_name=row.locator('td').nth(0).inner_text()
           print(f"{author_name} \t {Book_name}") #print only mukesh book

    # calculate total price of all teh books

    total_price=0
    for row in all_row_data[1:]:
        price=row.locator('td').nth(3).inner_text()
        total_price=total_price+int(price) 
        print("Total price:",total_price) #7100



