import pandas as pd
from respml.utils.utils_f import parse_config
from respml import pipeline
 
 
def main(config):
 
    # get prediction of the first dataset
    predict = pipeline.predict(config, save=False)
    predict_set = predict[-1]
 
    # get case id
    case_ids = predict_set.get_ehr_attr("case_id")
 
    # get output
    df_output = pd.DataFrame()
 
    for case_id in case_ids:
        df = pd.DataFrame(
            {
                "timestamp": predict_set[case_id].ml_timestamp,
                "prediction": predict_set[case_id].ml_prob,
            }
        )
 
        df["LinkedCaseID"] = case_id
 
        df_output = pd.concat([df_output, df], ignore_index=True)
 
    print(df_output)
 
 
if __name__ == "__main__":
 
    # read config file
    config = parse_config("config/5vitals_age_gender_12hrs_predict.yaml")
    # print(config)
 
    # # get prediction of the sample 1
    # config["load"]["params"]["data_path"] = "ehr_sample_1b.csv"
    # config["load"]["params"]["data_path"] = "ehr_sample_1a.csv"
    # main(config)
 
    # # get prediction of the sample 2
    # config["load"]["params"]["data_path"] = "ehr_sample_2.csv"
    # config["load"]["params"]["data_path"] = "test.csv"
    main(config)
 
    print("Complete")