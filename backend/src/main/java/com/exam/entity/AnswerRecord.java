package com.exam.entity;

import com.baomidou.mybatisplus.annotation.IdType;
import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;
import lombok.Data;

import java.math.BigDecimal;
import java.time.LocalDateTime;

@Data
@TableName("answer_record")
public class AnswerRecord {
    @TableId(type = IdType.AUTO)
    private Integer id;
    
    private Integer examId;
    
    private Integer studentId;
    
    private Integer questionId;
    
    private String answer;
    
    private BigDecimal score;
    
    private LocalDateTime createTime;
}