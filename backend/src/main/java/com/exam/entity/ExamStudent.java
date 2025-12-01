package com.exam.entity;

import com.baomidou.mybatisplus.annotation.TableName;
import lombok.Data;

import java.math.BigDecimal;
import java.time.LocalDateTime;

@Data
@TableName("exam_student")
public class ExamStudent {
    private Integer examId;
    
    private Integer studentId;
    
    private Integer status; // 0-not started, 1-in progress, 2-submitted, 3-absent
    
    private LocalDateTime startTime;
    
    private LocalDateTime endTime;
    
    private BigDecimal score;
}