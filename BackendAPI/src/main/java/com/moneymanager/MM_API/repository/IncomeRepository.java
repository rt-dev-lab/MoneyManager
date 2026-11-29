package com.moneymanager.MM_API.repository;

import com.moneymanager.MM_API.entity.Income;
import org.springframework.data.jpa.repository.JpaRepository;

public interface IncomeRepository extends JpaRepository<Income, Integer> {
    
}
