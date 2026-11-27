package com.moneymanager.MM_API.controller;

import java.util.List;


import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.*;


import com.moneymanager.MM_API.entity.CategoryIncome;
import com.moneymanager.MM_API.repository.CategoryIncomeRepository;

import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestParam;



@RestController 
@RequestMapping("/api/income-categories")
public class CategoryIncomeController {
    private final CategoryIncomeRepository repository;

    public CategoryIncomeController(CategoryIncomeRepository repository){
        this.repository = repository;
    }

    //CRUD operations for CategoryIncome

    // CREATE
    @PostMapping
    @ResponseStatus(HttpStatus.CREATED)
    public CategoryIncome create(@RequestBody CategoryIncome categoryIncome) {
        return repository.save(categoryIncome);
    }

    // READ
    @GetMapping
    public List<CategoryIncome> getAll() {
        return repository.findAll();
    }

    //UPDATE
    @PutMapping("/{id}")
    public CategoryIncome update(@PathVariable Integer id, @RequestBody CategoryIncome updated) {
        CategoryIncome existing = repository.findById(id).orElseThrow(() -> new RuntimeException("Category not found with id: " + id));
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
