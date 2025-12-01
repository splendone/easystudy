package com.exam.entity;

import com.baomidou.mybatisplus.annotation.IdType;
import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;
import lombok.Data;

import java.time.LocalDateTime;

@Data
@TableName("exam")
public class Exam {
    @TableId(type = IdType.AUTO)
    private Integer id;
    
    private Integer paperId;
    
    private String name;
    
    private LocalDateTime startTime;
    
    private LocalDateTime endTime;
    
    private Integer duration; // in minutes
    
    private Integer status; // 0-not started, 1-in progress, 2-finished
    
    private Integer teacherId;
    
    private LocalDateTime createTime;
}