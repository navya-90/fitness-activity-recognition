import pandas as pd
from glob import glob
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = PROJECT_ROOT / "data" / "raw" / "MetaMotion"
INTERIM_DATA_PATH = PROJECT_ROOT / "data" / "interim"

# # --------------------------------------------------------------
# # Read single CSV file
# # --------------------------------------------------------------
# single_file_acc = next(DATA_PATH.glob("*Accelerometer*.csv"))
# df_single = pd.read_csv(single_file_acc)

# single_file_gyro = next(DATA_PATH.glob("*Gyroscope*.csv"))
# df_single_gyro = pd.read_csv(single_file_gyro)

# # --------------------------------------------------------------
# # List all data in data/raw/MetaMotion
# # --------------------------------------------------------------
# files = glob(str(DATA_PATH / "*.csv"))
# len(files)

# # --------------------------------------------------------------
# # Extract features from filename
# # --------------------------------------------------------------
# f = files[0]

# filename = Path(f).name
# participant = filename.split("-")[0]
# label = filename.split("-")[1]
# category = filename.split("-")[2].rstrip("123").rstrip("_MetaWear_2019")

# df = pd.read_csv(f)
# df["participant"] = participant
# df["label"] = label
# df["category"] = category

# # --------------------------------------------------------------
# # Read all files
# # --------------------------------------------------------------
# acc_df = pd.DataFrame()
# gyr_df = pd.DataFrame()

# acc_set = 1
# gyr_set = 1

# for f in files:
#     filename = Path(f).name
#     participant = filename.split("-")[0]
#     label = filename.split("-")[1]
#     category = filename.split("-")[2].split("_")[0].rstrip("123").rstrip("_MetaWear_2019")

#     df = pd.read_csv(f)
#     df["participant"] = participant
#     df["category"] = category
#     df["label"] = label

#     if "Gyroscope" in f:
#         gyr_set += 1
#         df["set"] = gyr_set
#         gyr_df = pd.concat([gyr_df, df])

#     if "Accelerometer" in f:
#         acc_set += 1
#         df["set"] = acc_set
#         acc_df = pd.concat([acc_df, df])

# # --------------------------------------------------------------
# # Working with datetimes
# # --------------------------------------------------------------
# acc_df.info()
# acc_df.index = pd.to_datetime(acc_df["epoch (ms)"], unit="ms")
# gyr_df.index = pd.to_datetime(gyr_df["epoch (ms)"], unit="ms")

# del acc_df["epoch (ms)"]
# del acc_df["time (01:00)"]
# del acc_df["elapsed (s)"]

# del gyr_df["epoch (ms)"]
# del gyr_df["time (01:00)"]
# del gyr_df["elapsed (s)"]

# --------------------------------------------------------------
# Turn into function
# --------------------------------------------------------------
files = glob(str(DATA_PATH / "*.csv"))


def read_data_from_files(files):

    acc_df = pd.DataFrame()
    gyr_df = pd.DataFrame()

    acc_set = 1
    gyr_set = 1

    for f in files:
        filename = Path(f).name
        participant = filename.split("-")[0]
        label = filename.split("-")[1]
        category = filename.split("-")[2].split("_")[0].rstrip("123").rstrip("_MetaWear_2019")

        df = pd.read_csv(f)
        df["participant"] = participant
        df["category"] = category
        df["label"] = label

        if "Gyroscope" in f:
            gyr_set += 1
            df["set"] = gyr_set
            gyr_df = pd.concat([gyr_df, df])

        if "Accelerometer" in f:
            acc_set += 1
            df["set"] = acc_set
            acc_df = pd.concat([acc_df, df])

    acc_df.index = pd.to_datetime(acc_df["epoch (ms)"], unit="ms")
    gyr_df.index = pd.to_datetime(gyr_df["epoch (ms)"], unit="ms")

    del acc_df["epoch (ms)"]
    del acc_df["time (01:00)"]
    del acc_df["elapsed (s)"]

    del gyr_df["epoch (ms)"]
    del gyr_df["time (01:00)"]
    del gyr_df["elapsed (s)"]

    return acc_df, gyr_df


acc_df, gyr_df = read_data_from_files(files=files)


# --------------------------------------------------------------
# Merging datasets
# --------------------------------------------------------------
data_merged = pd.concat([acc_df.iloc[:, :3], gyr_df], axis=1)
data_merged.columns = [
    "acc_x",
    "acc_y",
    "acc_z",
    "gry_x",
    "gry_y",
    "gry_z",
    "participant",
    "category",
    "label",
    "set",
]

# --------------------------------------------------------------
# Resample data (frequency conversion)
# --------------------------------------------------------------

# Accelerometer:    12.500HZ
# Gyroscope:        25.000Hz

sampling = {
    "acc_x": "mean",
    "acc_y": "mean",
    "acc_z": "mean",
    "gry_x": "mean",
    "gry_y": "mean",
    "gry_z": "mean",
    "participant": "last",
    "category": "last",
    "label": "last",
    "set": "last",
}

data_merged.columns
data_merged[:100].resample(rule="200ms").apply(sampling)

#split by day
days = [g for n, g in data_merged.groupby(pd.Grouper(freq="D"))]
data_resampled = pd.concat(
    [df.resample(rule="200ms").apply(sampling).dropna() for df in days]
)

data_resampled["set"] = data_resampled["set"].astype("Int32")
data_resampled.info()

# --------------------------------------------------------------
# Export dataset
# --------------------------------------------------------------
INTERIM_DATA_PATH.mkdir(parents=True, exist_ok=True)
data_resampled.to_pickle(INTERIM_DATA_PATH / "01_data_processed.pkl")
