variable "aws_region" {
  description = "AWS region to deploy resources"
  type        = string
  default     = "af-south-1"  # Cape Town region
}

variable "project_name" {
  description = "Project name for resource naming"
  type        = string
  default     = "loadshedding-api"
}

variable "environment" {
  description = "Environment name"
  type        = string
  default     = "prod"
}