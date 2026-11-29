package com.moneymanager.MM_API.controller;

import com.moneymanager.MM_API.entity.Income;
import com.moneymanager.MM_API.repository.IncomeRepository;

import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.server.ResponseStatusException;

import java.util.List;


@RestController 
@RequestMapping ("/api/incomes")
public class IncomeController {
    private final IncomeRepository repository;

    public IncomeController( IncomeRepository repository){
        this.repository = repository;
    }

    @GetMapping
    public List<Income> getAll() {
        return repository.findAll();
    }

    @GetMapping("/{id}")
    public Income getById(@PathVariable Integer id) {
        return repository.findById(id).orElseThrow(() -> new ResponseStatusException(HttpStatus.NOT_FOUND, "Income not found"));    
    }

    @PostMapping 
    @ResponseStatus (HttpStatus.CREATED)
    public Income create(@RequestBody Income income){
        income.setId(null);
        return repository.save(income);
    }

    @PutMapping("/{id}")
    public Income update(@PathVariable Integer id, @RequestBody Income income){
        Income existing = repository.findById(id).orElseThrow(() -> new ResponseStatusException(HttpStatus.NOT_FOUND, "Income not found"));
        
        existing.setNote(income.getNote());
        existing.setSum(income.getSum());
        existing.setDate(income.getDate());
        existing.setCategoryIncome(income.getCategoryIncome());
        return repository.save(existing);
    }
    @DeleteMapping ("/{id}")
    @ResponseStatus (HttpStatus.NO_CONTENT)
    public void delete(@PathVariable Integer id){
        if (!repository.existsById(id)) {
            throw new ResponseStatusException(HttpStatus.NOT_FOUND, "Income not found");
        }
        repository.deleteById(id);
    }

    @DeleteMapping ("/batch")
    @ResponseStatus (HttpStatus.NO_CONTENT)
    public void deleteBatch(@RequestBody List<Integer> ids){
        if (ids != null && !ids.isEmpty()){
            repository.deleteAllById(ids);
        }
    }
}