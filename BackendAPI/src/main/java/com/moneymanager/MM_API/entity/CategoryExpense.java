package com.moneymanager.MM_API.entity;

import jakarta.persistence.*;

@Entity 
@Table(name = "category_expense")
public class CategoryExpense {
    @Id 
    @GeneratedValue (strategy = jakarta.persistence.GenerationType.IDENTITY)
    private Integer id; // Integer kann NULL sein, int kann nicht NULL sein

    @Column (name = "name", nullable = false, length = 45)
    private String name;

    // empty constructor for JPA
    public CategoryExpense() {
    }

    public Integer getId() {
        return id;
    }

    public void setId(Integer id) {
        this.id = id;
    }

    public String getName() {
        return name;
    }

    public void setName(String name) {
        this.name = name;
    }
}
