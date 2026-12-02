import React from 'react';

import FirstComp from './PassingData/FirstComp';
import SecondComp from './PassingData/SecondComp';
import ThirdComp from './PassingData/ThirdComp';

function App() {
  return (
    <div>
      <FirstComp name="CSE" />
      <SecondComp name="DataScience" />
      <ThirdComp name="ArtificialIntelligence" />
    </div>
  );
}

export default App;