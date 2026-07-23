pipeline {
    agent any

    environment {
        AWS_REGION           = 'us-east-1'
        AWS_ACCOUNT_ID       = '121470661777'
        ECR_REPO             = "${AWS_ACCOUNT_ID}.dkr.ecr.${AWS_REGION}.amazonaws.com/tux-app-lab4"
        IMAGE_TAG             = "${env.BUILD_NUMBER}"
        ANSIBLE_COLLECTIONS_PATH = '/usr/share/ansible/collections'
    }

    stages {
        // Etapa 1: construye la imagen UNA sola vez. Le ponemos dos
        // tags: el numero de build (trazabilidad, cada imagen queda
        // identificada) y "latest" (comodidad para pruebas rapidas).
        stage('Build imagen Docker') {
            steps {
                sh "docker build -t ${ECR_REPO}:${IMAGE_TAG} -t ${ECR_REPO}:latest ./app"
            }
        }

        // Etapa 2: sube el mismo artefacto a ECR. Las credenciales
        // vienen del usuario jenkins-ci, con permiso minimo, nunca
        // del usuario admin.
        stage('Push a ECR') {
            steps {
                withCredentials([[$class: 'AmazonWebServicesCredentialsBinding', credentialsId: 'aws-ecr-creds']]) {
                    sh """
                        aws ecr get-login-password --region ${AWS_REGION} | docker login --username AWS --password-stdin ${AWS_ACCOUNT_ID}.dkr.ecr.${AWS_REGION}.amazonaws.com
                        docker push ${ECR_REPO}:${IMAGE_TAG}
                        docker push ${ECR_REPO}:latest
                    """
                }
            }
        }

        // Etapa 3: le dice a la EC2 "bajate esta imagen puntual y
        // correla". No reconstruye nada del lado del servidor.
        stage('Deploy con Ansible') {
            steps {
                sshagent(credentials: ['ec2-ssh-key']) {
                    sh """
                        ansible-playbook -i inventory.ini deploy.yml \
                          --extra-vars "aws_account_id=${AWS_ACCOUNT_ID} aws_region=${AWS_REGION} image_tag=${IMAGE_TAG}"
                    """
                }
            }
        }
    }

    post {
        success {
            echo "Deploy exitoso: ${ECR_REPO}:${IMAGE_TAG}"
        }
        failure {
            echo "Fallo el pipeline, revisa el log de la etapa marcada en rojo."
        }
    }
}
