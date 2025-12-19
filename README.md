Face Recognition Attendance System (AWS Serverless)
🚀 Project Overview

This is a serverless, AI-powered attendance system built entirely on AWS. It leverages Amazon Rekognition, Lambda, S3, and DynamoDB to automatically detect faces and mark attendance.

Workflow:

Upload a face image to S3

AWS Lambda triggers and calls Rekognition to detect and match the face

Attendance is recorded in DynamoDB with a timestamp

System supports multiple users and can scale easily


🧩 Architecture

Services Used:

S3 → Stores uploaded images

AWS Lambda → Processes images, calls Rekognition, and updates DynamoDB

Amazon Rekognition → Detects and matches faces

DynamoDB → Stores attendance records


⚡ Features

Fully serverless and event-driven

Automated face registration via S3 + Lambda

Scalable for small teams to large organizations

Real-time attendance marking

Clear logs in CloudWatch for debugging


🛠️ Technologies

AWS Lambda (Python 3.12)

Amazon S3

Amazon Rekognition

Amazon DynamoDB

CloudWatch Logs


⚡ How to Use

Create S3 buckets for registration and attendance images

Create Rekognition collection (attendance-collection)

Deploy Lambda functions and attach S3 triggers

Upload face images to registration bucket → Lambda indexes faces automatically

Upload attendance images → Lambda matches faces and stores records in DynamoDB


📈 Outcome

Each recognized face generates a DynamoDB record with:

faceId

image (filename)

timestamp

Supports multiple users and multiple uploads

Fully serverless, automated, and scalable


🎯 Learning Outcomes

Event-driven AWS architecture

Using Rekognition for face detection and matching

Automating workflows with Lambda and S3 triggers

Storing and querying data with DynamoDB

Practical experience with serverless, AI-powered cloud solutions
