package com.exam.entity;

import com.baomidou.mybatisplus.annotation.IdType;
import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;
import lombok.Data;

import java.math.BigDecimal;
import java.time.LocalDateTime;

@Data
@TableName("paper")
public class Paper {
    @TableId(type = IdType.AUTO)
    private Integer id;
    
    private String name;
    
    private BigDecimal totalScore;
    
    private Integer timeLimit; // in minutes
    
    private Integer questionCount;
    
    private Integer teacherId;
    
    private LocalDateTime createTime;
}