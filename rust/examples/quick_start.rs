use crawlora_fever::{Client, FeverTopCitiesParams, ModelFeverTopCitiesResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .fever
        .top_cities(Default::default())
        .await?;
    let data: ModelFeverTopCitiesResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
