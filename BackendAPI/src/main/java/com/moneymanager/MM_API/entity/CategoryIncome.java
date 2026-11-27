package com.moneymanager.MM_API.entity;

import jakarta.persistence.*;

@Entity 
@Table (name = "category_income")
public class CategoryIncome {
    @Id
    @GeneratedValue (strategy = jakarta.persistence.GenerationType.IDENTITY)
    private Integer id; // Integer kann NULL sein, int kann nicht NULL sein

    @Column (name = "name", nullable = false, length = 45)
    private String name;

    public CategoryIncome() {
    }

    public Integer getId() {
        return id;
    }

    public String getName() {
        return name;
    }

    public void setId(Integer id) {
        this.id = id;
    }

    public void setName(String name) {
        this.name = name;
    }
}
