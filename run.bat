pytest -s -v -m "sanity" --html Reports/report.html testCases/ --browser chrome

:: pytest -s -v -m "sanity" --html Reports/report_firefox.html testCases/ --browser firefox

:: The below commands will not be executed

:: pytest -s -v -m "sanity or regression" --html Reports/report.html testCases/ --browser chrome

:: pytest -s -v -m "sanity and regression" --html Reports/report.html testCases/ --browser chrome

:: pytest -s -v -m "regression" --html Reports/report.html testCases/ --browser chrome