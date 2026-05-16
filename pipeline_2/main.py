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

    pd.set_option('display.max_rows', None)
    print(df_output)
    pd.reset_option('display.max_rows') 
 
if __name__ == "__main__":
 
    # read config file

    # 5 vital sign
    # config = parse_config("config/5vitals_age_gender_12hrs_predict.yaml")
    # # print(config)
    # config["load"]["params"]["data_path"] = "ehr_sample_5vitals_1.csv"
    # main(config)

    # config = parse_config("config/5vitals_age_gender_12hrs_predict.yaml")
    # # print(config)
    # config["load"]["params"]["data_path"] = "ehr_sample_5vitals_2.csv"
    # main(config)

     # 3 vital sign
    # config = parse_config("config/3vitals_age_gender_predict.yaml")
    # # print(config)
    # config["load"]["params"]["data_path"] = "ehr_sample_3vitals_1.csv"
    # main(config)

    # config = parse_config("config/3vitals_age_gender_predict.yaml")
    # # print(config)
    # config["load"]["params"]["data_path"] = "ehr_sample_3vitals_2.csv"
    # main(config)

    # config = parse_config("config/3vitals_age_gender_predict.yaml")
    # # print(config)
    # config["load"]["params"]["data_path"] = "3_test.csv"
    # main(config)


     # 2 vital sign
    config = parse_config("config/2vitals_age_gender_predict.yaml")
    # print(config)
    config["load"]["params"]["data_path"] = "ehr_sample_2vitals_1.csv"
    main(config)

    config = parse_config("config/2vitals_age_gender_predict.yaml")
    # print(config)
    config["load"]["params"]["data_path"] = "ehr_sample_2vitals_2.csv"
    main(config)

    # config = parse_config("config/2vitals_age_gender_predict.yaml")
    # # print(config)
    # config["load"]["params"]["data_path"] = "test.csv"
    # main(config)


    # config = parse_config("config/3vitals_age_gender_predict.yaml")
    # # print(config)
    # # config["load"]["params"]["data_path"] = "ehr_sample_3vitals_1.csv"
    # config["load"]["params"]["data_path"] = "ehr_sample_3vitals_1.csv"

    # main(config)

    print("Complete")