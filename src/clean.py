{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 6,
   "id": "fc355d83-8b7b-447b-a3af-2c964225d37e",
   "metadata": {},
   "outputs": [],
   "source": [
    "import pandas as pd\n",
    "df = pd.read_csv(\"books_raw.csv\")\n",
    "\n",
    "print(df.isnull().sum())\n",
    "df.drop_duplicates(inplace=True)\n",
    "\n",
    "\n",
    "df[\"price\"] = df[\"price\"].str.replace(\"$\", \"\", regex=False)\n",
    "df[\"price\"] = pd.to_numeric(df[\"price\"])\n",
    "\n",
    "\n",
    "rating_map = {\n",
    "    \"One\": 1, \"Two\": 2, \"Three\": 3,\n",
    "    \"Four\": 4, \"Five\": 5\n",
    "}\n",
    "df[\"rating\"] = df[\"rating\"].map(rating_map)\n",
    "\n",
    "df[\"desc_length\"] = (\n",
    "    df[\"description\"].fillna(\"\").str.split().str.len()\n",
    ")\n",
    "\n",
    "df[\"title_length\"] = df[\"title\"].str.len()\n",
    "\n",
    "df[\"category\"] = df[\"category\"].str.strip()\n",
    "\n",
    "print(df.isnull().sum())\n",
    "print(df.head())\n",
    "df.to_csv(\n",
    "    \"data/processed/books_clean.csv\",\n",
    "    index=False\n",
    ")\n",
    "print(\"\\nCleaned file saved successfully!\")\n",
    "print(df.dtypes)\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 5,
   "id": "76e4910f-73b1-48b2-ab96-1b6b3c076b04",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "title          0\n",
      "price          0\n",
      "rating         0\n",
      "product_url    0\n",
      "dtype: int64\n",
      "title          object\n",
      "price          object\n",
      "rating         object\n",
      "product_url    object\n",
      "dtype: object\n"
     ]
    }
   ],
   "source": [
    "print(df.isnull().sum())\n",
    "print(df.dtypes)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "53bc48d9-994a-4d15-be54-26cc92dc1c3f",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python [conda env:base] *",
   "language": "python",
   "name": "conda-base-py"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.9"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
