package com.moneymanager.MM_API.entity;

import jakarta.persistence.*;
import java.math.BigDecimal;
import java.time.LocalDate;



@Entity 
@Table (name = "income")
public class Income {

    @Id 
    @GeneratedValue (strategy = jakarta.persistence.GenerationType.IDENTITY)
    private Integer id;

    @Column (length = 45)
    private String note;

    @Column (nullable = false, precision = 12, scale = 2)
    private BigDecimal sum;

    @Column (name = "in_date")
    private LocalDate date;

    @ManyToOne 
    @JoinColumn (name = "in_category_key")
    private CategoryIncome categoryIncome;
    
    
    public Income() {
    }

    public Integer getId() {
        return id;
    }

    public void setId(Integer id) {
        this.id = id;
    }

    public String getNote() {
        return note;
    }

    public void setNote(String note) {
        this.note = note;
    }

    public BigDecimal getSum() {
        return sum;
    }

    public void setSum(BigDecimal sum) {
        this.sum = sum;
    }

    public LocalDate getDate() {
        return date;
    }

    public void setDate(LocalDate date) {
        this.date = date;
    }

    public CategoryIncome getCategoryIncome() {
        return categoryIncome;
    }

    public void setCategoryIncome(CategoryIncome categoryIncome) {
        this.categoryIncome = categoryIncome;
    }
    
}
