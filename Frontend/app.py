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
        df_I.insert(0, "Select", False)

        keep_cols = ["id","date", "note", "sum", "categoryIncome.name", "Select"]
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
        return pd.DataFrame()  # Return an empty DataFrame if no data is available
def getIncomesCategoryDF():
    incomesCategory = requests.get(f"{API_BASE_URL}/api/income-categories", timeout=10)
    incomesCategory.raise_for_status()
    incomesCategory_json = incomesCategory.json()

    if incomesCategory_json:
        df_IC = pd.json_normalize(incomesCategory_json)
        df_IC.insert(0, "Select", False)

        keep_cols = ["name", "Select"]
        existing_cols = [c for c in keep_cols if c in df_IC.columns]

        df_IC = df_IC[existing_cols].rename(columns={"name": "Kategorie"})
        return df_IC
    else:
        return pd.DataFrame()  # Return an empty DataFrame if no data is available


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
    st.header("Incomes")

    # Anzeige der Incomes in DF table
    # ====================================================================
    
    df_I = getIncomesDF()
    
    edited_incomes = st.data_editor(
        df_I,
        use_container_width=True,
        hide_index=True,
        disabled=[col for col in df_I.columns if col != "Select"],
        column_config={
            "Select": st.column_config.CheckboxColumn(
                "Select",
                default=False,
            )
        },
        key="incomes_table_editor",
    )

    selected_incomes = edited_incomes[edited_incomes["Select"]]
    if not selected_incomes.empty:
        st.caption(f"{len(selected_incomes)} Eintrag/Einträge ausgewählt.")
    






    # Anzeige der Income Kategorien in DF table
    # ====================================================================
    st.subheader("Income Categorys")


    df_IC = getIncomesCategoryDF()
    
    
    st.dataframe(df_IC, use_container_width=True)
    
    st.divider()


    st.subheader("Edit Income / Add New Income")
    st.selectbox("Select Income to Edit", options=df_I["id"].tolist(), key="select_income_to_edit")
    col1, col2, col3, col4 = st.columns([0.25, 0.25, 0.25, 0.25], vertical_alignment="bottom")
    with col1:
        st.date_input("Edit Income Date", key="edit_income_date")
    with col2:
        st.text_input("Edit Income Note", key="edit_income_note")
    with col3:
        st.number_input("Edit Income Sum", key="edit_income_sum")
    with col4:
        st.selectbox("Edit Income Category", options=df_IC["Kategorie"].tolist(), key="edit_income_category")

    col1, col2 = st.columns([0.5, 0.5], vertical_alignment="bottom")
    with col1:
        st.button("Add Income", key="add_income_button")
    with col2:
        st.button("Edit Income", key="edit_income_button")
            



    st.divider()
    st.subheader("Remove Income")
    
    col1, col2, col3 = st.columns([0.5, 0.25, 0.25], vertical_alignment="bottom")
    
    with col1:
        st.selectbox("Remove by Income ID", options=df_I["id"].tolist(), key="select_income_id")
    with col2:
        st.button("Remove", key="remove_income_button")
                
    with col3:
        st.button("Remove Selected", key="remove_selected_income_button")

    st.divider()


    st.subheader("Category Management")
    col1, col2 = st.columns([0.5, 0.5],vertical_alignment="bottom")
    with col1:
        incomeCategoryName = st.text_input("Add Category", key="new_income_category_name")
        st.button("Add Category", key="create_income_category_button")
    with col2:
        st.selectbox("Remove Category", options=df_IC["Kategorie"].tolist(), key="select_income_category")
        col1, col2 = st.columns([0.5, 0.5],vertical_alignment="bottom")
        with col1:
            st.button("Remove", key="remove_income_category_button")
        with col2:
            st.button("Remove Selected", key="remove_selected_income_category_button")
    
    
       



    
    

            

        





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