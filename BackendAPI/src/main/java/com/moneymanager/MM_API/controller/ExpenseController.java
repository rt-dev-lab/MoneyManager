package com.moneymanager.MM_API.controller;

import com.moneymanager.MM_API.entity.Expense;
import com.moneymanager.MM_API.repository.ExpenseRepository;

import org.springframework.format.annotation.DateTimeFormat;
import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.server.ResponseStatusException;

import java.util.List;
import java.time.LocalDate;


@RestController 
@RequestMapping ("/api/expenses")
public class ExpenseController {
    private final ExpenseRepository repository;

    public ExpenseController( ExpenseRepository repository){
        this.repository = repository;
    }

    @GetMapping
    public List<Expense> getAll(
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

    @GetMapping("/{id}")
    public Expense getById(@PathVariable Integer id) {
        return repository.findById(id).orElseThrow(() -> new ResponseStatusException(HttpStatus.NOT_FOUND, "Expense not found"));
    }


    @PostMapping
    @ResponseStatus (HttpStatus.CREATED)
    public Expense create(@RequestBody Expense expense){
        expense.setId(null);
        return repository.save(expense);
    }

    @PutMapping("/{id}")
    public Expense update(@PathVariable Integer id, @RequestBody Expense expense){
        Expense existing = repository.findById(id).orElseThrow(() -> new ResponseStatusException(HttpStatus.NOT_FOUND, "Expense not found"));

        existing.setNote(expense.getNote());
        existing.setSum(expense.getSum());
        existing.setDate(expense.getDate());
        existing.setCategoryExpense(expense.getCategoryExpense());
        return repository.save(existing);
    }

    @DeleteMapping("/{id}")
    @ResponseStatus (HttpStatus.NO_CONTENT)
    public void delete(@PathVariable Integer id){
        if (!repository.existsById(id)) {
            throw new ResponseStatusException(HttpStatus.NOT_FOUND, "Expense not found");
        }
        repository.deleteById(id);
    }

    @DeleteMapping("/batch")
    @ResponseStatus(HttpStatus.NO_CONTENT)
    public void deleteByIds(@RequestBody List<Integer> ids) {
        if (ids != null && !ids.isEmpty()) {
            repository.deleteAllById(ids);
        }
    }
}
