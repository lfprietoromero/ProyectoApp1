terraform {
  required_version = ">= 1.0.0"
}

# Variables
variable "app_name" {
  description = "Nombre de la aplicación"
  default     = "proyectoapp1"
}

variable "app_port" {
  description = "Puerto de la aplicación"
  default     = 8000
}

variable "app_env" {
  description = "Entorno de la aplicación"
  default     = "development"
}

# Crear directorio de la app
resource "local_file" "env_file" {
  filename = "${path.module}/../.env"
  content  = <<-EOF
    APP_ENV=${var.app_env}
    APP_PORT=${var.app_port}
  EOF
}

# Output
output "app_config" {
  value = {
    name = var.app_name
    port = var.app_port
    env  = var.app_env
  }
}
