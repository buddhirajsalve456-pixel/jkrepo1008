node{
    def PYTHON="C:\\Users\\BRANDED PC\\AppData\\Local\\Programs\\Python\\Python313\\python.exe"

    try{
        stage('Checkout'){
            checkout scm
        }
        stage('Extract data'){
            bat '"%PYTHON%" extract.py'
        }
    }

    catch(err){
        echo "Pipeline failed:${err}"
        currentBuild.result='Failure'
    }
    finally{
        echo 'Pipelin completed'
    }
}