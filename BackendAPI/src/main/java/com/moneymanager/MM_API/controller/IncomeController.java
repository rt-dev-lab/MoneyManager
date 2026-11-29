package com.moneymanager.MM_API.controller;

import com.moneymanager.MM_API.entity.Income;
import com.moneymanager.MM_API.repository.IncomeRepository;

import org.springframework.format.annotation.DateTimeFormat;
import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.server.ResponseStatusException;

import java.util.List;
import java.time.LocalDate;


@RestController 
@RequestMapping ("/api/incomes")
public class IncomeController {
    private final IncomeRepository repository;

    public IncomeController( IncomeRepository repository){
        this.repository = repository;
    }

    // Get all incomes or filter by date range 
    @GetMapping
    public List<Income> getAll(
        @RequestParam (required = false) @DateTimeFormat(iso = DateTimeFormat.ISO.DATE) LocalDate startDate,
        @RequestParam (required = false) @DateTimeFormat(iso = DateTimeFormat.ISO.DATE) LocalDate endDate
    ) {
        if (startDate == null && endDate == null)
            return repository.findAll();

        if (startDate == null)
            return repository.findByDateLessThanEqual(endDate);

        if (endDate == null)
            return repository.findByDateGreaterThanEqual(startDate);

        return repository.findByDateBetween(startDate, endDate);
    }

    // Get a single income by ID
    @GetMapping("/{id}")
    public Income getById(@PathVariable Integer id) {
        return repository.findById(id).orElseThrow(() -> new ResponseStatusException(HttpStatus.NOT_FOUND, "Income not found"));    
    }

    // Create a new income
    @PostMapping 
    @ResponseStatus (HttpStatus.CREATED)
    public Income create(@RequestBody Income income){
        income.setId(null);
        return repository.save(income);
    }

    // Update an existing income by ID
    @PutMapping("/{id}")
    public Income update(@PathVariable Integer id, @RequestBody Income income){
        Income existing = repository.findById(id).orElseThrow(() -> new ResponseStatusException(HttpStatus.NOT_FOUND, "Income not found"));
        
        existing.setNote(income.getNote());
        existing.setSum(income.getSum());
        existing.setDate(income.getDate());
        existing.setCategoryIncome(income.getCategoryIncome());
        return repository.save(existing);
    }

    // Delete a single income by ID
    @DeleteMapping ("/{id}")
    @ResponseStatus (HttpStatus.NO_CONTENT)
    public void delete(@PathVariable Integer id){
        if (!repository.existsById(id)) {
            throw new ResponseStatusException(HttpStatus.NOT_FOUND, "Income not found");
        }
        repository.deleteById(id);
    }


    // Delete multiple incomes by a list of IDs
    @DeleteMapping ("/batch")
    @ResponseStatus (HttpStatus.NO_CONTENT)
    public void deleteBatch(@RequestBody List<Integer> ids){
        if (ids != null && !ids.isEmpty()){
            repository.deleteAllById(ids);
        }
    }
}