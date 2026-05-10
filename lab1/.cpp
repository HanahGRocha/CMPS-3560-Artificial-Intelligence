#include <fstream>
#include <sstream>
#include <iostream>
#include <cstdlib>

/*
*	Function that reads data from a CSV into a 2-D array.
*/
template <size_t rows, size_t cols>
void readCSV(double(&array)[rows][cols], char* filename) {
	std::ifstream file(filename);

	for (size_t row = 0; row < rows; ++row)
	{
		std::string line;
		std::getline(file, line);

		if (!file.good())
			break;

		std::stringstream iss(line);

		for (size_t col = 0; col < cols; ++col)
		{
			std::string val;
			std::getline(iss, val, ',');

			std::stringstream convertor(val);
			convertor >> array[row][col];
		}
	}
}

/*
*	Function that displays data values
*/
template <size_t rows, size_t cols>
void displayValues(double(&array)[rows][cols]) {
	for (int row = 0; row < rows; ++row)
	{
		for (int col = 0; col < cols; col++) {
			std::cout << array[row][col] << ' ';
		}

		std::cout << std::endl;
	}
}


int main(int argc, char* argv[])
{
	// Your code here
	// File Usage validation
    if(argc < 2){
        std::cout << "Usage: " << argv[0] << " <csv_filename> " << std::endl;
        return 1;
    }

	// Use readCSV to create data array
    // Subset of 100 samples
    const int rows = 100;
    // Two Columns: petal length and Type.
    const int columns = 2;
    // declaring array to represent samples.
    double data[rows][columns] = {0};

	// displayValues
    readCSV(data, argv[1]);
    std::cout << "CSV Data: " << std::endl;
    displayValues(data);

	// for loop which classifies each element in array using if statement
    int correctOutputs = 0;

    for(int i = 0; i < rows; i++){
        double petalLength = data[i][0];
        int groundTruth = static_cast<int>(data[i][1]);
        int predictedType = 0;


        if( petalLength < 1.7 ){
            predictedType = 1;
        }else if (petalLength >= 1.7){
            predictedType = 2;
        }
	    // compare predicted class with groundtruth.
        if(predictedType == groundTruth){
            correctOutputs++;
        }
        //output predictedType vs ground
        std::cout << "Row " << i+1 << " : Petal Length = " << petalLength << ", Ground Truth = " 
                       << groundTruth << ", Predicted = " << predictedType << std::endl; 
    }
	// compare predicted class with groundtruth.
    std::cout << "Correct Predictions: " << correctOutputs << "/" << rows << " = " 
              << (static_cast<double>(correctOutputs)/rows) * 100 << "%" <<std::endl;

	return 0;
}




