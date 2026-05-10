#include <fstream>
#include <sstream>
#include <iostream>
#include <cstdlib>

/*
 * Function that reads data from a CSV into a 2-D array.
 */
template <size_t rows, size_t cols>
void readCSV(double (&array)[rows][cols], const char* filename) {
    std::ifstream file(filename);

    for (size_t row = 0; row < rows; ++row) {
        std::string line;
        std::getline(file, line);

        if (!file.good())
            break;

        std::stringstream iss(line);

        for (size_t col = 0; col < cols; ++col) {
            std::string val;
            std::getline(iss, val, ',');

            std::stringstream convertor(val);
            convertor >> array[row][col];
        }
    }
}

/*
 * Function that displays data values.
 */
template <size_t rows, size_t cols>
void displayValues(double (&array)[rows][cols]) {
    for (int row = 0; row < rows; ++row) {
        for (int col = 0; col < cols; col++) {
            std::cout << array[row][col] << ' ';
        }
        std::cout << std::endl;
    }
}

int main(int argc, char* argv[]) {
    // File usage validation
    if (argc < 2) {
        std::cout << "Usage: " << argv[0] << " <csv_filename>" << std::endl;
        return 1;
    }

    // Use readCSV to create data array
    const int rows = 100; // Adjust based on your dataset
    const int columns = 2; // Two columns: petal length and type
    double data[rows][columns] = {0};

    // Read data from CSV
    readCSV(data, argv[1]);

    // Display the data
    std::cout << "CSV Data:" << std::endl;
    displayValues(data);

    // Classify elements in the array and compare predictions
    int correctOutputs = 0;

    for (int i = 0; i < rows; i++) {
        double petalLength = data[i][0];
        int groundTruth = static_cast<int>(data[i][1]);
        int predictedType = 0;

        // Classification logic
        if (petalLength < 1.7) {
            predictedType = 1;
        } else {
            predictedType = 2;
        }

        // Compare predicted class with ground truth
        if (predictedType == groundTruth) {
            correctOutputs++;
        }

        // Output predicted type vs ground truth
        std::cout << "Row " << i + 1 << ": Petal Length = " << petalLength
                  << ", Ground Truth = " << groundTruth
                  << ", Predicted = " << predictedType << std::endl;
    }

    // Display summary of correct predictions
            std::cout << "Correct Predictions: " << correctOutputs << "/" << rows << " = "
                      << (static_cast<double>(correctOutputs) / rows) * 100 << "%" << std::endl;
    
 return 0;
}

