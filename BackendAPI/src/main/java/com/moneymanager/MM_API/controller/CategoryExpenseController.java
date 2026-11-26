package com.moneymanager.MM_API.controller;

import java.util.List;

import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.ResponseStatus;
import org.springframework.web.bind.annotation.RestController;

import com.moneymanager.MM_API.entity.CategoryExpense;
import com.moneymanager.MM_API.repository.CategoryExpenseRepository;


@RestController
@RequestMapping("/api/expense-categories")
public class CategoryExpenseController {
    private final CategoryExpenseRepository repository;

    public CategoryExpenseController(CategoryExpenseRepository repository) {
        this.repository = repository;
    }


    //CRUD operations for CategoryExpense

    // CREATE
    @PostMapping
    @ResponseStatus(HttpStatus.CREATED)
    public CategoryExpense create(@RequestBody CategoryExpense categoryExpense) {
        return repository.save(categoryExpense);
    }

    // READ
    @GetMapping
    public List<CategoryExpense> getAll() {
        return repository.findAll();
    }

    //UPDATE
    @PutMapping("/{id}")
    public CategoryExpense update(@PathVariable Integer id, @RequestBody CategoryExpense updated) {
        CategoryExpense existing = repository.findById(id).orElseThrow(() -> new RuntimeException("Category not found with id: " + id));
        existing.setName(updated.getName());
        return repository.save(existing);
    }

    // DELETE
    @DeleteMapping("/{id}")
    @ResponseStatus(HttpStatus.NO_CONTENT)
    public void delete(@PathVariable Integer id) {
        repository.deleteById(id);
    }

    
}
