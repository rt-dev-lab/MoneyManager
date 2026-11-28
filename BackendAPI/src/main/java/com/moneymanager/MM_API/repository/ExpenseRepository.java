package com.moneymanager.MM_API.repository;

import com.moneymanager.MM_API.entity.Expense;
import org.springframework.data.jpa.repository.JpaRepository;


public interface ExpenseRepository extends JpaRepository<Expense, Integer>{
}
