
provider "aws" {
  region = "us-east-1"
}

resource "aws_eks_cluster" "velocityos" {
  name     = "velocityos-cluster"
  role_arn = "arn:aws:iam::123456789012:role/EKSRole"
  vpc_config {
    subnet_ids = ["subnet-abc123"]
  }
}
