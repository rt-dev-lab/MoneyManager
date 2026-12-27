import os
import requests
import streamlit as st
import pandas as pd



# Backend API anfragen
API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8080")
st.set_page_config(page_title="Money Manager")


def getIncomesDF():
    incomes = requests.get(f"{API_BASE_URL}/api/incomes", timeout=10)
    incomes.raise_for_status()
    incomes_json = incomes.json()

    if incomes_json:
        df_I = pd.json_normalize(incomes_json)

        keep_cols = ["id","date", "note", "sum", "categoryIncome.name"]
        existing_cols = [c for c in keep_cols if c in df_I.columns]
        
        df_I = df_I[existing_cols].rename(
            columns={
                "date": "Datum",
                "note": "Notiz",
                "sum": "Betrag",
                "categoryIncome.name": "Kategorie",
            }
        )
        return df_I
    else:
        col = ["id", "Datum", "Notiz", "Betrag", "Kategorie"]
        return pd.DataFrame(columns=col)  # Return an empty DataFrame if no data is available

def getIncomesCategoryDF():
    incomesCategory = requests.get(f"{API_BASE_URL}/api/income-categories", timeout=10)
    incomesCategory.raise_for_status()
    incomesCategory_json = incomesCategory.json()

    if incomesCategory_json:
        df_IC = pd.json_normalize(incomesCategory_json)

        keep_cols = ["id", "name"]
        existing_cols = [c for c in keep_cols if c in df_IC.columns]

        df_IC = df_IC[existing_cols].rename(columns={"name": "Kategorie"})
        return df_IC
    else:
        col = ["id", "Kategorie"]
        return pd.DataFrame(columns=col)  # Return an empty DataFrame if no data is available

def addIncome(date, note, sum, category_id):
    json = {
        "date": date.strftime("%Y-%m-%d") if hasattr(date, "strftime") else str(date),
        "note": note or "",
        "sum": float(sum),
        "categoryIncome": {"id": int(category_id)},
    }
    response = requests.post(f"{API_BASE_URL}/api/incomes", json=json, timeout=10)
    response.raise_for_status()
    return response.json()

def editIncome(id, date, note, sum, category_id):
    json = {
            "date": date.strftime("%Y-%m-%d") if hasattr(date, "strftime") else str(date),
            "note": note or "",
            "sum": float(sum),
            "categoryIncome": {"id": int(category_id)},
        }
    response = requests.put(f"{API_BASE_URL}/api/incomes/{id}", json=json, timeout=10)
    response.raise_for_status()
    return response.json()

def removeIncome(id):
    response = requests.delete(f"{API_BASE_URL}/api/incomes/{id}", timeout=10)
    response.raise_for_status()
    if response.content:
        return response.json()
    return None

def addIncomeCategory(name):
    json = {
            "name": name
        }
    response = requests.post(f"{API_BASE_URL}/api/income-categories", json=json, timeout=10)
    response.raise_for_status()
    return response.json()

def removeIncomeCategory(id):
    response = requests.delete(f"{API_BASE_URL}/api/income-categories/{id}", timeout=10)
    response.raise_for_status()
    if response.content:
        return response.json()
    return None



def getExpensesDF():
    expenses = requests.get(f"{API_BASE_URL}/api/expenses", timeout=10)
    expenses.raise_for_status()
    expenses_json = expenses.json()

    if expenses_json:
        df_E = pd.json_normalize(expenses_json)
        df_E.insert(0, "Select", False)

        keep_cols = ["id","date", "note", "sum", "categoryExpense.name", "Select"]
        existing_cols = [c for c in keep_cols if c in df_E.columns]

        df_E = df_E[existing_cols].rename(
            columns={
                "date": "Datum",
                "note": "Notiz",
                "sum": "Betrag",
                "categoryExpense.name": "Kategorie",
            }
        )
        return df_E
    else:
        return pd.DataFrame()  # Return an empty DataFrame if no data is available
def getExpensesCategoryDF():
    expensesCategory = requests.get(f"{API_BASE_URL}/api/expense-categories", timeout=10)
    expensesCategory.raise_for_status()
    expensesCategory_json = expensesCategory.json()

    if expensesCategory_json:
        df_EC = pd.json_normalize(expensesCategory_json)
        df_EC.insert(0, "Select", False)

        keep_cols = ["name", "Select"]
        existing_cols = [c for c in keep_cols if c in df_EC.columns]

        df_EC = df_EC[existing_cols].rename(columns={"name": "Kategorie"})
        return df_EC
    else:
        return pd.DataFrame()  # Return an empty DataFrame if no data is available



expenses = requests.get(f"{API_BASE_URL}/api/expenses", timeout=10)
expenses.raise_for_status()
expenses_json = expenses.json()

expensesCategory = requests.get(f"{API_BASE_URL}/api/expense-categories", timeout=10)
expensesCategory.raise_for_status()
expensesCategory_json = expensesCategory.json()







tab1, tab2, tab3 = st.tabs(["Incomes", "Expenses", "Stats"])

# =====================================================================
# TAB 1: INCOMES
# =====================================================================

with tab1:
    # Anzeige der Incomes in DF table
    # ====================================================================
    st.header("Incomes")    
    df_I = getIncomesDF()
    st.dataframe(df_I, use_container_width=True)


    # Anzeige der Income Kategorien in DF table
    # ====================================================================
    st.subheader("Income Categorys")
    df_IC = getIncomesCategoryDF()
    st.dataframe(df_IC, use_container_width=True)
    st.divider()

    # Add / Edit Income
    # ====================================================================
    st.subheader("Edit Income / Add New Income")
    select_income_to_edit = st.selectbox("Select Income to Edit", options=df_I["id"].tolist())
    col1, col2, col3, col4 = st.columns([0.25, 0.25, 0.25, 0.25], vertical_alignment="bottom")
    with col1:
        edit_income_date = st.date_input("Edit Income Date")
    with col2:
        edit_income_note = st.text_input("Edit Income Note")
    with col3:
        edit_income_sum = st.number_input("Edit Income Sum", min_value=0.0, step=0.01, format="%.2f")
    with col4:
        edit_income_category = st.selectbox("Edit Income Category", options=df_IC["Kategorie"].tolist())

    col1, col2 = st.columns([0.5, 0.5], vertical_alignment="bottom")
    with col1:
        add_income_button = st.button("Add Income")
    with col2:
        edit_income_button = st.button("Edit Income")

    # Add Income Btn
    if add_income_button:
        category_id = df_IC.loc[df_IC["Kategorie"] == edit_income_category, "id"].iloc[0]
        addIncome(edit_income_date, edit_income_note, edit_income_sum, category_id)
        st.rerun()

    # Edit Income Btn
    if edit_income_button:
        category_id = df_IC.loc[df_IC["Kategorie"] == edit_income_category, "id"].iloc[0]
        editIncome(select_income_to_edit, edit_income_date, edit_income_note, edit_income_sum, category_id)
        st.rerun()

    st.divider()

    # Remove Income
    # ====================================================================
    st.subheader("Remove Income")
    
    col1, col2 = st.columns([0.75, 0.11], vertical_alignment="bottom")
    
    with col1:
        select_income_id = st.selectbox("Remove by Income ID", options=df_I["id"].tolist())
    with col2:
        remove_income_button = st.button("Remove", key= "1")

    # Remove Income Btn
    if remove_income_button:
        removeIncome(select_income_id)
        st.rerun()
                
    st.divider()

    # Add / Remove Income Category
    # ====================================================================
    st.subheader("Category Management")
    col1, col2 = st.columns([0.5, 0.5],vertical_alignment="bottom")
    with col1:
        incomeCategoryName = st.text_input("Add Category")
        create_income_category_button = st.button("Add Category")
    with col2:
        select_income_category = st.selectbox("Remove Category", options=df_IC["Kategorie"].tolist())
        remove_income_category_button = st.button("Remove")
    

    # Add Income Category Btn
    if create_income_category_button: 
        addIncomeCategory(incomeCategoryName)
        st.rerun()

    # Remove Income Category Btn
    if remove_income_category_button:
        category_id = df_IC.loc[df_IC["Kategorie"] == select_income_category, "id"].iloc[0]
        removeIncomeCategory(category_id)
        st.rerun()



    
    

            

        





# =====================================================================
# TAB 2: EXPENSES
# =====================================================================

with tab2:
    st.header("Expenses")

    # Anzeige der Expenses in DF table
    # ====================================================================
    if expenses_json:
        df = pd.json_normalize(expenses_json)

        keep_cols = ["date", "note", "sum", "categoryExpense.name"]
        existing_cols = [c for c in keep_cols if c in df.columns]

        df = df[existing_cols].rename(
            columns={
                "date": "Datum",
                "note": "Notiz",
                "sum": "Betrag",
                "categoryExpense.name": "Kategorie",
            }
        )
        st.dataframe(df, use_container_width=True)
    else:
        st.info("Keine Einträge vorhanden.")



    # Anzeige der Expense Kategorien kompakt im Expander
    # ====================================================================
    st.subheader("Expense Categorys")
    if expensesCategory_json:
        df = pd.json_normalize(expensesCategory_json)
        keep_cols = ["name"]
        existing_cols = [c for c in keep_cols if c in df.columns]
        df = df[existing_cols].rename(columns={"name": "Kategorie"})
        st.dataframe(df, use_container_width=True)









# =====================================================================
# TAB 3: STATS
# =====================================================================
with tab3:
    st.header("Stats")
    st.write("This is the Stats tab.")








with st.sidebar:
    st.header("Filter Options")
    st.tabs(["Incomes", "Expenses"])