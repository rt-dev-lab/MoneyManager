package com.moneymanager.MM_API.repository;

import com.moneymanager.MM_API.entity.Income;
import org.springframework.data.jpa.repository.JpaRepository;

import java.util.List;
import java.time.LocalDate;

public interface IncomeRepository extends JpaRepository<Income, Integer> {
    List<Income> findByDateBetween(LocalDate startDate, LocalDate endDate);
    List<Income> findByDateGreaterThanEqual(LocalDate startDate);
    List<Income> findByDateLessThanEqual(LocalDate endDate);
}
