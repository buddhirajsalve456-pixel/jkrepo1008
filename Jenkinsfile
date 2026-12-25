pipeline{
    agent any

    triggers{
        cron('*/2 * * * *')
    }
    environment{
        PYTHON='C:\\Users\\BRANDED PC\\AppData\\Local\\Programs\\Python\\Python313\\python.exe'
    }

    stages{
        stage('Checkout'){
            steps{
                checkout scm
            }
        }
        stage("setup python"){
            steps{
                bat '"%PYTHON%" --version'
            }
        }
        stage("Extract"){
            steps{
                bat '"%PYTHON%" extract.py'
            }
        }
    }
    post{
        success{
            echo "Pipeline Completed"
        }
        failure{
            echo "Pipeline Failed"
        }
    }
}