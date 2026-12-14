import os
import requests
import streamlit as st
import pandas as pd



# Backend API anfragen
API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8080")

incomes = requests.get(f"{API_BASE_URL}/api/incomes", timeout=10)
incomes.raise_for_status()
incomes_json = incomes.json()

incomesCategory = requests.get(f"{API_BASE_URL}/api/income-categories", timeout=10)
incomesCategory.raise_for_status()
incomesCategory_json = incomesCategory.json()



expenses = requests.get(f"{API_BASE_URL}/api/expenses", timeout=10)
expenses.raise_for_status()
expenses_json = expenses.json()

expensesCategory = requests.get(f"{API_BASE_URL}/api/expense-categories", timeout=10)
expensesCategory.raise_for_status()
expensesCategory_json = expensesCategory.json()







tab1, tab2, tab3 = st.tabs(["Incomes", "Expenses", "Stats"])

with tab1:
    st.header("Incomes")

    # Anzeige der Incomes in DF table
    # ====================================================================
    if incomes_json:
        df = pd.json_normalize(incomes_json)

        keep_cols = ["date", "note", "sum", "categoryIncome.name"]
        existing_cols = [c for c in keep_cols if c in df.columns]

        df = df[existing_cols].rename(
            columns={
                "date": "Datum",
                "note": "Notiz",
                "sum": "Betrag",
                "categoryIncome.name": "Kategorie",
            }
        )
        st.dataframe(df, use_container_width=True)
    else:
        st.info("Keine Einträge vorhanden.")


    # Anzeige der Income Kategorien in DF table
    # ====================================================================
    st.subheader("Income Categorys")

    if incomesCategory_json:
        df = pd.json_normalize(incomesCategory_json)

        keep_cols = ["name"]
        existing_cols = [c for c in keep_cols if c in df.columns]

        df = df[existing_cols].rename(columns={"name": "Kategorie"})
        st.dataframe(df, use_container_width=True)
        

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
    if expensesCategory_json:
        df = pd.json_normalize(expensesCategory_json)
        keep_cols = ["name"]
        existing_cols = [c for c in keep_cols if c in df.columns]
        df = df[existing_cols].rename(columns={"name": "Kategorie"})
        st.dataframe(df, use_container_width=True)








with tab3:
    st.header("Stats")
    st.write("This is the Stats tab.")






