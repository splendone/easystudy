package com.exam.entity;

import com.baomidou.mybatisplus.annotation.TableName;
import lombok.Data;

import java.math.BigDecimal;

@Data
@TableName("paper_question")
public class PaperQuestion {
    private Integer paperId;
    
    private Integer questionId;
    
    private Integer orderNum;
    
    private BigDecimal score;
}