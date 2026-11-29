package com.moneymanager.MM_API.repository;

import com.moneymanager.MM_API.entity.Expense;
import org.springframework.data.jpa.repository.JpaRepository;


import java.util.List;
import java.time.LocalDate;


public interface ExpenseRepository extends JpaRepository<Expense, Integer>{
    List<Expense> findByDateBetween(LocalDate startDate, LocalDate endDate);
    List<Expense> findByDateGreaterThanEqual(LocalDate startDate);
    List<Expense> findByDateLessThanEqual(LocalDate endDate);
}
