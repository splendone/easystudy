package com.exam.entity;

import com.baomidou.mybatisplus.annotation.IdType;
import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;
import lombok.Data;

import java.math.BigDecimal;
import java.time.LocalDateTime;

@Data
@TableName("question")
public class Question {
    @TableId(type = IdType.AUTO)
    private Integer id;
    
    private String type; // 'single', 'multiple', 'true_false', 'fill', 'essay'
    
    private String content;
    
    private String options; // JSON format
    
    private String answer;
    
    private BigDecimal score;
    
    private Integer difficulty;
    
    private Integer teacherId;
    
    private Integer status; // 0-pending, 1-approved, 2-disabled
    
    private LocalDateTime createTime;
}