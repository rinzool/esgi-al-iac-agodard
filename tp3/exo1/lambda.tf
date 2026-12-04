# Compresse le fichier app.py sans qu'on le fasse nous même 
data "archive_file" "app" {
  type        = "zip"
  source_file = "${path.module}/app.py"
  output_path = "${path.module}/app.zip"
}

resource "aws_lambda_function" "EsgiAlM2AGodardTp3Exo1" {
  filename      = data.archive_file.app.output_path
  function_name = "EsgiAlM2AGodardTp3Exo1"
  role          = aws_iam_role.EsgiAlM2LambdaAGodardTp3Exo1.arn
  handler       = "app.handler"
  code_sha256   = data.archive_file.app.output_base64sha256

  runtime = "python3.13"

  tags = {
    school    = "esgi"
    promotion = "al-m2"
    user      = "AGodard"
  }
}