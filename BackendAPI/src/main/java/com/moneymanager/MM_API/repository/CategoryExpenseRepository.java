package com.moneymanager.MM_API.repository;

import com.moneymanager.MM_API.entity.CategoryExpense;
import org.springframework.data.jpa.repository.JpaRepository;

public interface CategoryExpenseRepository extends JpaRepository<CategoryExpense, Integer> {
    
}
